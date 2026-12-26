#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
"""Check a sliced Bambu Studio 3MF before printing.

usage: check_3mf.py FILE.3mf [--min-margin MM]
Exit code: 0 pass, 1 fail, 2 could not check.

By-object plates: follows the sliced moves and fails if the head (as a circle)
or the rod would pass a finished object that is still taller than it.
Objects are boxes; arcs are checked by end points; macros are not interpreted.
"""
import argparse, json, math, re, sys, zipfile
import xml.etree.ElementTree as ET

WORD = re.compile(r"([XYZE])(-?\d*\.?\d+)")


def num(s, key):
    v = s.get(key)
    if isinstance(v, list):
        v = v[0] if v else None
    return None if v is None else float(v)


def follow(lines, radius, rod_h, rod_d):
    """Return (boxes in print order, smallest head gap below a finished top, problems)."""
    x = y = z = e = 0.0
    rel_e = rel = False
    cur = None
    order, box, probs = [], {}, {}
    gap = math.inf
    for n, line in enumerate(lines, 1):
        if line.startswith("; start printing object"):
            m = re.search(r"id: (\d+)", line)
            cur = m.group(1) if m else None
            if cur and cur not in box:
                order.append(cur)
                box[cur] = [math.inf, -math.inf, math.inf, -math.inf, 0.0]
            continue
        if line.startswith("; stop printing object"):
            cur = None
            continue
        code = line.split(";", 1)[0].strip()
        head = code.split(" ", 1)[0]
        if head in ("G90", "G91"):
            rel = head == "G91"
        elif head in ("M82", "M83"):
            rel_e = head == "M83"
        elif head == "G92":
            for k, v in WORD.findall(code):
                if k == "E":
                    e = float(v)
        if head not in ("G0", "G1", "G2", "G3"):
            continue
        w = {k: float(v) for k, v in WORD.findall(code)}
        px, py, pz = x, y, z
        if rel:
            x, y, z = x + w.get("X", 0), y + w.get("Y", 0), z + w.get("Z", 0)
        else:
            x, y, z = w.get("X", x), w.get("Y", y), w.get("Z", z)
        ext = 0.0
        if "E" in w:
            ext = w["E"] if (rel_e or rel) else w["E"] - e
            e = e + w["E"] if (rel_e or rel) else w["E"]
        if cur and ext > 0 and ("X" in w or "Y" in w):
            b = box[cur]
            b[0], b[1] = min(b[0], px, x), max(b[1], px, x)
            b[2], b[3] = min(b[2], py, y), max(b[3], py, y)
            b[4] = max(b[4], z)
        if len(order) < 2:
            continue
        low = min(pz, z)
        done = [o for o in order if o != order[-1]]
        steps = None
        for o in done:
            b = box[o]
            if low >= b[4] - 1e-6:
                continue
            if steps is None:
                k = max(1, int(math.hypot(x - px, y - py) // 2) + 1)
                steps = [(px + (x - px) * i / k, py + (y - py) * i / k,
                          pz + (z - pz) * i / k) for i in range(k + 1)]
            for sx, sy, sz in steps:
                if sz >= b[4] - 1e-6:
                    continue
                dx = max(b[0] - sx, 0, sx - b[1])
                dy = max(b[2] - sy, 0, sy - b[3])
                d = math.hypot(dx, dy)
                gap = min(gap, d)
                if d < radius:
                    probs["head", o] = min(probs.get(("head", o), (math.inf, 0)), (d, n))
                if sz + rod_h < b[4] and dy < rod_d:
                    probs["rod", o] = min(probs.get(("rod", o), (math.inf, 0)), (dy, n))
    return order, box, gap, probs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--min-margin", type=float, default=0.0, help="extra head clearance to require, mm")
    a = ap.parse_args()
    try:
        z = zipfile.ZipFile(a.file)
        names = set(z.namelist())
        cfg = json.loads(z.read("Metadata/project_settings.config"))
        info = ET.fromstring(z.read("Metadata/slice_info.config"))
    except (OSError, KeyError, zipfile.BadZipFile, ValueError, ET.ParseError) as err:
        print(f"UNKNOWN: not a readable sliced Bambu 3MF ({err}). Slice it first.")
        return 2
    radius, rod_h, rod_d, lid = (num(cfg, "extruder_clearance_" + k)
                                for k in ("max_radius", "height_to_rod", "dist_to_rod", "height_to_lid"))
    print("Printer:", cfg.get("printer_settings_id"), "| plate:", cfg.get("curr_bed_type"))
    fail = unknown = False
    plates = info.findall("plate")
    if not plates:
        print("UNKNOWN: no sliced plates.")
        return 2
    for p in plates:
        meta = {m.get("key"): m.get("value") for m in p.findall("metadata")}
        i = meta.get("index")
        t = int(float(meta.get("prediction") or 0))
        print(f"\nPlate {i}: {t // 3600} h {t % 3600 // 60} min, {meta.get('weight')} g, supports: {meta.get('support_used')}")
        for f in p.findall("filament"):
            print(f"  slot {f.get('id')}: {f.get('type')} {f.get('color')} {f.get('used_g')} g")
        objs = {o.get("identify_id"): o.get("name") for o in p.findall("object")}
        if meta.get("outside") == "true":
            fail = True
            print("  FAIL: something lies outside the printable area")
        try:
            seq = json.loads(z.read(f"Metadata/plate_{i}.json")).get("is_seq_print")
        except KeyError:
            seq = None
        if seq is None:
            unknown = True
            print("  UNKNOWN: can't tell whether this plate prints by object")
            continue
        if not seq:
            print("  By layer: no by-object clearance to check")
            continue
        g = f"Metadata/plate_{i}.gcode"
        if g not in names or None in (radius, rod_h, rod_d):
            unknown = True
            print("  UNKNOWN: G-code or clearance limits are missing")
            continue
        order, box, gap, probs = follow(z.read(g).decode("utf-8", "replace").splitlines(),
                                        radius + a.min_margin, rod_h, rod_d)
        if len(order) < len(objs) or not order:
            unknown = True
            print(f"  UNKNOWN: found {len(order)} of {len(objs)} objects in the G-code")
            continue
        print("  Order:", ", then ".join(f"{objs.get(o, o)} ({box[o][4]:.1f} mm)" for o in order))
        if lid is not None:
            for o in order[:-1]:
                if box[o][4] > lid:
                    fail = True
                    print(f"  FAIL: {objs.get(o, o)} is taller than the {lid:g} mm lid limit")
        for (kind, o), (d, n) in probs.items():
            fail = True
            need = radius + a.min_margin if kind == "head" else rod_d
            print(f"  FAIL: {kind} passes {d:.1f} mm from {objs.get(o, o)}, needs {need:g} mm (G-code line {n})")
        if not probs:
            if math.isinf(gap):
                print("  PASS: no later move goes below a finished object")
            else:
                print(f"  PASS: nearest head pass {gap:.1f} mm, needs {radius:g} mm, margin {gap - radius:.1f} mm")
                if gap - radius < 5:
                    print("  NOTE: tight. Don't move, rotate or auto-arrange anything.")
        print("  REMINDER: turn timelapse off in the send window")
    print("\nRESULT:", "FAIL" if fail else "UNKNOWN" if unknown else "PASS")
    return 1 if fail else 2 if unknown else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

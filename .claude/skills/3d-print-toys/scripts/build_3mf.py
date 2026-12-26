#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Juan (maxiplux)
# SPDX-License-Identifier: MIT
"""Build a multi-plate Bambu Studio 3MF from STLs and a layout JSON.

usage: build_3mf.py LAYOUT.json OUT.3mf [--settings FILE] [--slice] [--studio EXE]

STL paths are relative to the layout file. Each STL must lie on its print face.
"at" is the centre of the part on the bed in mm; "rot" is 0, 90, 180 or 270.
--settings takes a .3mf or project_settings.config saved by Bambu Studio;
the default is the bundled P2S / 0.4 mm / PLA project. --slice never prints.
"""
import argparse, json, os, struct, subprocess, sys, tempfile, zipfile
from pathlib import Path
from xml.sax.saxutils import quoteattr as q

DEFAULT = Path(__file__).resolve().parent.parent / "assets" / "p2s-pla-project-settings.config"
XML = '<?xml version="1.0" encoding="UTF-8"?>'


def read_stl(path):
    b = path.read_bytes()
    n = struct.unpack_from("<I", b, 80)[0] if len(b) >= 84 else 0
    if not n or len(b) != 84 + 50 * n:
        sys.exit(f"{path}: not a binary STL")
    verts, tris, seen = [], [], {}
    for i in range(n):
        f = struct.unpack_from("<9f", b, 84 + 50 * i + 12)
        t = []
        for k in range(0, 9, 3):
            key = tuple(round(v, 5) for v in f[k:k + 3])
            if key not in seen:
                seen[key] = len(verts)
                verts.append(key)
            t.append(seen[key])
        if len(set(t)) == 3:
            tris.append(t)
    return verts, tris


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("layout", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--settings", type=Path, default=DEFAULT)
    ap.add_argument("--slice", action="store_true")
    ap.add_argument("--studio", default=os.environ.get("BAMBU_STUDIO", r"C:\Program Files\Bambu Studio\bambu-studio.exe"))
    a = ap.parse_args()
    spec = json.loads(a.layout.read_text(encoding="utf-8"))
    if a.settings.suffix.lower() == ".3mf":
        with zipfile.ZipFile(a.settings) as z:
            cfg = json.loads(z.read("Metadata/project_settings.config"))
    else:
        cfg = json.loads(a.settings.read_text(encoding="utf-8"))
    colors, slots = spec["colors"], len(cfg["filament_colour"])
    if len(colors) != slots:
        sys.exit(f"The settings have {slots} filament slots but the layout lists {len(colors)} colors")
    by_object = spec.get("by_object", True)
    cfg.update(filament_colour=colors, enable_prime_tower="0",
               print_sequence="by object" if by_object else "by layer",
               curr_bed_type=spec.get("bed_type", "Textured PEI Plate"))
    pts = [tuple(map(float, p.split("x"))) for p in cfg["printable_area"]]
    bed_x, bed_y = max(p[0] for p in pts), max(p[1] for p in pts)
    bed_z = float(cfg["printable_height"])

    names = spec["plates"]
    cols = 1
    while cols * cols < len(names):
        cols += 1
    res, build, model, plates, nid = [], [], [], {}, 1
    for o in spec["objects"]:
        if not 1 <= o["plate"] <= len(names) or not 1 <= o["slot"] <= slots:
            sys.exit(f"{o['name']}: plate or slot out of range")
        parts = []
        for p in o["parts"]:
            verts, tris = read_stl(a.layout.parent / p["stl"])
            lo = [min(v[i] for v in verts) for i in range(3)]
            hi = [max(v[i] for v in verts) for i in range(3)]
            cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2
            turns, odd = divmod(p.get("rot", 0), 90)
            if odd:
                sys.exit(f"{p['name']}: rot must be a multiple of 90")
            c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][turns % 4]
            moved = [((v[0] - cx) * c - (v[1] - cy) * s + p["at"][0],
                      (v[0] - cx) * s + (v[1] - cy) * c + p["at"][1], v[2] - lo[2]) for v in verts]
            xs, ys = [v[0] for v in moved], [v[1] for v in moved]
            if min(xs) < 0 or min(ys) < 0 or max(xs) > bed_x or max(ys) > bed_y or hi[2] - lo[2] > bed_z:
                sys.exit(f"{p['name']}: outside the {bed_x:g} x {bed_y:g} x {bed_z:g} mm print volume")
            print(f"{p['name']}: {max(xs) - min(xs):.1f} x {max(ys) - min(ys):.1f} x {hi[2] - lo[2]:.1f} mm, plate {o['plate']}")
            res.append(f'<object id="{nid}" type="model"><mesh><vertices>'
                       + "".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>' % v for v in moved)
                       + "</vertices><triangles>"
                       + "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(t) for t in tris)
                       + "</triangles></mesh></object>")
            parts.append((nid, p["name"]))
            nid += 1
        oid, nid = nid, nid + 1
        res.append(f'<object id="{oid}" type="model"><components>'
                   + "".join(f'<component objectid="{i}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>' for i, _ in parts)
                   + "</components></object>")
        row, col = divmod(o["plate"] - 1, cols)
        build.append(f'<item objectid="{oid}" transform="1 0 0 0 1 0 0 0 1 {col * bed_x * 1.2} {-row * bed_y * 1.2} 0" printable="1"/>')
        model.append(f'<object id="{oid}"><metadata key="name" value={q(o["name"])}/><metadata key="extruder" value="{o["slot"]}"/>'
                     + "".join(f"<metadata key={q(k)} value={q(str(v))}/>" for k, v in o.get("settings", {}).items())
                     + "".join(f'<part id="{i}" subtype="normal_part"><metadata key="name" value={q(n)}/>'
                               '<metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></part>' for i, n in parts)
                     + "</object>")
        plates.setdefault(o["plate"], []).append(oid)
    for k, name in enumerate(names, 1):
        if k not in plates:
            sys.exit(f"Plate {k} is empty")
        model.append(f'<plate><metadata key="plater_id" value="{k}"/><metadata key="plater_name" value={q(name)}/>'
                     '<metadata key="locked" value="true"/>'
                     + ('<metadata key="print_sequence" value="by object"/>' if by_object else "")
                     + "".join(f'<model_instance><metadata key="object_id" value="{i}"/><metadata key="instance_id" value="0"/></model_instance>'
                               for i in plates[k]) + "</plate>")

    a.out.parent.mkdir(parents=True, exist_ok=True)
    work = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
    raw = Path(work.name) / "in.3mf"
    with zipfile.ZipFile(raw, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", XML + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="text/xml"/></Types>')
        z.writestr("_rels/.rels", XML + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model", XML + '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">'
                   f'<metadata name="Application">BambuStudio-{cfg["version"]}</metadata><metadata name="BambuStudio:3mfVersion">1</metadata>'
                   f'<resources>{"".join(res)}</resources><build>{"".join(build)}</build></model>')
        z.writestr("Metadata/model_settings.config", f'{XML}<config>{"".join(model)}</config>')
        z.writestr("Metadata/project_settings.config", json.dumps(cfg, indent=1, ensure_ascii=False))
    result = raw
    if a.slice:
        if not Path(a.studio).is_file():
            sys.exit(f"Bambu Studio not found at {a.studio}; pass --studio")
        r = subprocess.run([a.studio, "--debug", "1", "--slice", "0", "--export-3mf", "out.3mf",
                            "--outputdir", work.name, str(raw)], cwd=work.name, capture_output=True, text=True, errors="replace")
        result = Path(work.name) / "out.3mf"
        if r.returncode or not result.is_file():
            j = Path(work.name) / "result.json"
            why = json.loads(j.read_text(encoding="utf-8")).get("error_string") if j.is_file() else (r.stderr or r.stdout)[-800:]
            sys.exit(f"Slicing failed (exit {r.returncode}): {why}")
    a.out.write_bytes(result.read_bytes())
    print("Wrote", a.out, "- sliced; now run check_3mf.py" if a.slice else "- not sliced")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

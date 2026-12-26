# Design and safety

Numbers marked *unproven* come from one design and had no fit result when this was written.

## Assembly a toddler can do
- No tools, no loose fasteners, identical repeated parts, large grips.
- Gravity first: drop in, stack over a post, then lock with one motion such as a quarter turn.
- Let one part trap another. In the car, the body closes the axle slots so the wheels can't leave.
- Widen the mouth of slots and holes (2-5 mm chamfers) so parts find their way in.

## Hazards to design out

| Hazard | Approach |
|---|---|
| Swallowed piece | No piece, whole *or broken*, should fit a cylinder 31.7 mm wide and 25.4 to 57.1 mm deep. Make snapped-off ends wider than that. |
| Cracks and sharp edges | Round thin corners; add root fillets where posts and axles begin. |
| Glued or stuck-on details | Recess eyes, lights and logos into the part. |
| Finger traps | Review every gap that opens or closes, wheel arches above all. |
| Tall post | Broad flat tip with rounded edges. |
| Falls apart when lifted | Test the lock with the toy hanging from its top part. |
| Heat | PLA softens in a hot car or strong sun. Tell the user. |

Avoid magnets, button cells, cords and small hardware for young children.

## Printability
- One flat face per part on the bed; 45 degree slopes instead of supports.
- Split by color so each part is a single filament.
- Strength is lowest across layers: posts and axles printed upright rely on walls, so add walls before infill.

## Starting clearances (*unproven*, PLA, 0.4 mm nozzle)
- Turning axle in an open slot: 0.8 mm on the radius.
- Post in a hole: 0.75 mm per side.
- Wheel to arch: 3 mm.

## Checks
1. No overlapping parts when assembled.
2. Wheels turn through a full circle; parts can travel along their assembly path.
3. Loads: a 20 kg push on the tallest feature, 20 kg on a wheel, 150 N pull on the lock. Aim for an estimated factor of at least 2. A poor print can be far weaker.
4. Fall estimate from 75 cm onto a hard floor for each corner, edge and wheel.

### Quick fall estimate
From a static stress test at each impact point, take the stiffness `k` (load / deflection) and the load `L` where it first fails. With energy `E = mass * g * height` and floor give `c`:

`F = k * (sqrt((c/2)^2 + 2*E/k) - c/2)`, and `F / L` above 1 means damage is likely.

It is rough and ignores rebound and print quality. Use it to compare designs, not to promise survival. Do it *before* polishing the look: in the car it forced a redesign.

If falls stay above 1x, tell the user plainly, consider a tougher filament such as PETG (then redo the fit test and settings), and rely on the physical drop test.

## Before a child uses it
Give the user these steps:
1. Remove strings and sand rough edges; wipe off the dust.
2. Pull and twist every part hard, especially posts and axles.
3. Assemble it, then lift it by its top part. Nothing should come off.
4. With no child nearby, drop it four times from 90 cm onto a hard floor, on a different side each time. Take it apart and inspect it in good light.
5. Discard anything cracked. Don't glue it: a repair can fail and hide a loose piece.
6. Inspect again after hard falls and from time to time. Supervise play.

This is a home check, not toy-safety certification. If the toy will be sold or given out, tell the user that proper testing applies.

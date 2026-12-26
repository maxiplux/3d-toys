# Bambu Studio and P2S printing

## Contents
Plate planning, settings, head clearance, sending a plate, during the print, controlling Bambu Studio, troubleshooting.

## Plate planning
- For long unattended runs, use "by object": finish one color, then the next. One filament change purged about 0.35 g in the car.
- Put the shorter object first when possible. The head and rods must pass what is already printed.
- One color per plate is the fallback when objects can't be spaced far enough.
- Don't combine by-object printing with a prime tower or timelapse.
- Match slots by *looking* at the AMS. Confirm each spool holds enough filament.

## Settings used in the car (PLA, 0.4 mm nozzle)

| Part type | Walls | Infill | Layer |
|---|---|---|---|
| Base with post | 5 | 15% | 0.24 mm |
| Body shell | 4 | 15% | 0.20 mm |
| Wheels with axles | 8 | 25% | 0.20 mm |
| Cabin or cover | 4 | 15% | 0.24 mm |

Textured PEI plate, no supports, no prime tower.

## Head clearance
`check_3mf.py` reads the limits from the 3MF and follows the sliced moves. The P2S profile gave a 72 mm head radius, 32.5 mm height to the rod and 36.5 mm distance to the rod.

It treats each object as a box, checks arcs by their end points, and doesn't read start, end or timelapse macros. So it supports Bambu Studio's own check and doesn't replace it. If the margin is only a few mm, tell the user not to move or auto-arrange parts.

## Sending a plate
1. Read the Device tab: the printer must be idle, with the previous job at 100%. Read any HMS alert and tell the user.
2. Start the live camera. Check that the bed is empty and clean, the plate is seated and no strand hangs from the nozzle.
3. Select the plate, choose **Print plate**, and check the plate name, printer, nozzle, plate type, AMS slots, time and grams. Turn **timelapse off** for by-object plates.
4. Stop. Summarize that in a few lines, list what the user must check, and ask whether this plate can start.
5. After the yes, look at the live camera *again*. In the car, the user said yes, but scraps were still on the bed and a strand was on the nozzle, and this was only noticed after sending.
6. Send, then confirm on the Device tab that the right job began.

For the next plate, start again at step 1.

## During the print
- Ask the user to watch the first layer. You can't clear a jam remotely.
- If something is wrong before the first layer, tell the user at once to press Pause, and how to clean with tweezers because the nozzle and bed are hot.
- Let the bed cool before removing parts.

## Controlling Bambu Studio
- Prefer the background app tools for reading. Slice, print and camera controls accept only real mouse input, so they need full-screen control. The user must be at the PC to approve it.
- Release control whenever waiting for an answer.
- Take a new screenshot after getting control back; the window may have changed.
- Close update offers without installing them. Never change firmware or network settings unasked.
- If its window is minimized and can't be captured, open the 3MF by its path to get a new window.

## Troubleshooting

| Problem | Try |
|---|---|
| "Floating cantilever" warning | Look at that area in the layer preview before accepting it. |
| Time differs from the estimate | Compare object settings; height-range settings override global ones. |
| Part lifts or drags scraps | Stop, clean the plate, start that plate again. |
| Axle or lock too tight | Change the clearance parameter and reprint only the fit test. |
| "Threaded rods need lubrication" | Tell the user; best done while the printer is idle. |
| Settings rejected after a Bambu Studio update | Save a fresh P2S project in Bambu Studio and pass it with `--settings`. |

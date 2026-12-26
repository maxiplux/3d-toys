# Build guide

The same steps are in the **Build it** tab of the [3D design](https://claude.ai/code/artifact/0048fdfd-db78-4305-8c80-35ba7f2f1022), where each one is shown in 3D.

## Tools

Bambu P2S, Soldering iron, Wire strippers and cutters, Calipers, Multimeter, Computer with Arduino IDE.

## Before you start

### Order the right versions

- Board: have it made and assembled with the files in `ENVIAR-A-LA-EMPRESA/`, and have someone who knows electronics check them first.
- ESP32: ESP-WROOM-32, 38 pins, USB-C, pins already soldered, and pin names that match the ones printed on the board. Not 30 pins, not a C3 or S3.
- Motors: a TT motor kit, 1:48, with leads and 65 mm rubber wheels.
- Wheels: solid faces if you can. Otherwise fill every hole with epoxy putty, level with the face, and let it harden fully.

### Measure what you bought

- Motors go in pockets 19 mm wide.
- The battery holder must be the open, flat kind, at most 62 × 64 × 16 mm.
- If yours differ, change the model before you print.
- Print with dry PETG. The chassis and the belly door need a few supports. Clear them all out, above all under the lip at the nose and behind the two latches.

## Steps

### 1. Load the program first

- Do this while the board is still on its own.
- In Arduino IDE, install “esp32 by Espressif”, version 3.
- Pick ESP32 Dev Module, open toy_car.ino, and press Upload.
- The program is in `program/toy_car/`.

### 2. Thread the straps and ties

- Do this now, because the board tray covers the slots.
- Two straps go through the four wide slots at the nose half, lying in their channels with both ends hanging down, hooks and loops ready to close.
- Four cable ties go through the small slots, two on each side. Leave them open.

### 3. Drop the switch in from above

- Solder 25 cm of solid wire to each switch leg and cover both with heat-shrink.
- Lead the wires toward the nose through the tunnel, then lower the switch into its slot, rocker facing out through the tail.
- Lay foam on a piece of foam tape on top, level with the deck. The board tray then holds it down.

### 4. Stick the board tray on the deck

- Lay strips of foam tape on the deck, then press the tray onto them for 30 seconds.
- The end with two low stops and no wall faces the nose. Leave the wire hole in front of it open.
- Wait a day before you pull on it.

### 5. Click the board into the tray

- The black terminals go at the nose. Slip the edge by MOTOR R under the three stiff hooks.
- Press the other edge down until all three springy clips click over it. No screws.
- To take it out, bend those clips outward one at a time.

### 6. Drop in and tie the motors

- Solder 15 cm of solid wire to each motor lead and cover the joint with heat-shrink.
- Shafts slide down the open slots, metal cans toward the nose. Lead the wires up the hole in the deck.
- Close both ties round each motor, with the heads in the middle tunnel, and pull tight so the motor sits on the deck. Trim the ends.
- The motors shouldn't move or touch the door.

### 7. Push the wheels on

- Line up the flat sides of shaft and wheel.
- Hold the motor from inside and push hard, but keep the wheel off the body.
- Each wheel should take a 7 kg (15 lb) pull. If one slips off, bond it to the shaft with epoxy.

### 8. Fit the battery holder

- Hold it against the deck, open side out of the belly, between the straps. No batteries yet.
- Keep the wire groove clear, and pad the sides with foam.
- Use an open holder. One with a cover is too tall.

### 9. Push the wires into the terminals

- No batteries yet. Lead every wire up the hole in the deck.
- Bare 6 mm of each end and push it in until it stops. Then tug it: it should stay. To release it, press the orange button.
- BATTERY: black to −, red to +. SWITCH: its two wires, either way round.
- MOTOR L and MOTOR R: left and right as if you sat in the car.
- Cut the battery leads as short as they'll reach, about 8 cm, and slide heat-shrink over the whole red one. The fuse is on the board, so nothing protects this piece if it gets pinched. For stranded wire, hold the orange button down while you push it in.

### 10. Test before the ESP32 goes in

- Switch off. Add 4 new batteries of one kind, + and − as marked in the holder. Never mix old and new.
- Close both straps tightly round holder and batteries, overlapping at least 5 cm, on the open side.
- Switch on. The small green light should come on. Measure between the 5V and GND holes: expect 4.8 to 6.5 V.
- No light, heat or a smell: switch off, take the batteries out and find out why first.

### 11. Plug in the ESP32

- Switch off first. USB socket toward the nose.
- Check that 5V, GND and 25, 26, 27, 32, 33 on the ESP32 line up with the same names on the board. If one doesn't, don't plug it in.
- Press it straight down with both thumbs.

### 12. Drive it upside down

- iPhone or Android: install Bluefruit Connect, connect to ToyCar-1, then Controller, Control Pad.
- Hold each arrow. The car stops after 2 seconds, so press again to go on.
- If a wheel turns backward, switch off and swap its two wires. If left and right are mixed up, swap MOTOR L and MOTOR R.
- Never plug in USB while the car is switched on.

### 13. Click the belly door shut

- Tilt the door and slip its raised front edge over the lip at the nose, as far as it goes.
- Swing the tail up flat, then slide the door about 4 mm toward the tail until both latches click.
- Check that no wire is pinched and that the door can't slide back.

### 14. Click the body on

- Hook the nose first, then press the tail until both sides click.

### 15. Pull and drop it yourself first

- Before any child gets it, with batteries in:
- Pull with 7 kg (15 lb), using a luggage scale, for 10 seconds each, on the body, door, both wheels and the switch.
- Then drop the car four times from 3 ft (90 cm) onto a hard floor, a different way each time.
- If anything opens, cracks or comes loose, don't hand it over. Repeat this after any later crack or repair.

### 16. Put the key out of reach

- Batteries: push the wide pair of pins up into the groove under the nose, both at once, and slide the door toward the nose.
- Electronics: push the narrow pair into the two tail holes and lift the body.
- An adult keeps the key and changes the batteries. Take them out for storage.
- Stay with children while they play. Keep the car away from stairs, and hair and fingers away from its wheels.

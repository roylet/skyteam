# Building Tandem

## Measure first

The model guesses these sizes. Check them against the real parts, then change the named setting in the model if they differ.

| Measure | Model uses | Setting |
|---|---|---|
| Your dice | 16 mm | Dice size |
| Width of the game's track strips | 52 mm slot | Track strip width |
| Thickness of the track strips | 3.2 mm slot | Height of the track slot |
| Length of one space on a strip | 29 mm (window is 38 mm deep) | window size in the deck |
| Coffee tokens | up to 16.5 mm | Coffee token spot |
| Reroll tokens | up to 21 mm | Reroll token spot |
| Plane, intern and other tokens | bins 19.4 mm wide, 16.4 mm deep | token bin sizes |
| Widest flat part (boards, screens, booklets) | up to 180 mm | Storage base: brackets |
| Longest flat part | up to 268 mm | Storage base |
| All flat parts and strips in one pile | up to 20 mm under the crossbar | Storage base: Height |
| Tallest thing on the deck, keys out | 15 mm (lid leaves 18 mm) | Lid: Height |
| Key switch | 12.2 mm hole, 28 mm deep | Power switch hole |
| Toggle switch thread | 6.5 mm hole | Toggle bush hole |
| Toggle body and tags, below the panel | 14 mm | Case height under the deck |
| LED spacing on the strip | 16.67 mm (60 per metre) | LED strip pitch |
| LED strip thickness, with its sleeve | 3.5 mm | LED strip thickness |
| 3 x AA holder | 58 x 48 x 15 mm | battery hatch and case opening |

Dice size, strip width and LED pitch each appear in several parts, so change them everywhere together.

## Shopping list

Catalogue numbers are Jaycar's. Check stock and price before you go.

| Qty | Part | Cat. no. |
|---|---|---|
| 1 | Arduino-compatible Nano | XC4414 |
| 1 | WS2812B LED strip, 2 m, 120 LEDs (30 used) | XC4390 |
| 10 | SPDT miniature toggle, solder tag | ST0335 |
| 2 | Key switch, on/off, 12 mm hole | SM1034, see below |
| 1 | 3 x AA flat holder with leads | PH9274 |
| 1 | Inline fuse holder and 500 mA fuse | |
| 1 | 470 ohm resistor | |
| 1 | 470 uF electrolytic capacitor, 10 V or more | |
| | Light hook-up wire, heatshrink, solder | |
| 4 | Rubber feet, about 12 mm wide and 4 mm tall | |
| 9 | M3 x 10 screws: deck to case | |
| 2 | M3 x 10 screws: battery hatch | |
| 8 | M3 x 10 screws: latch pins, 4 in the lid and 4 in the storage base | |
| 4 | M3 x 16 screws and nylon-insert nuts: latch pivots | |
| 4 | M3 x 30 screws and nuts: joining the storage base halves | |
| 4 | M3 x 12 screws and nuts: joining the lid halves | |
| 8 | M3 x 12 screws and nuts: LED bars | |
| 4 | M3 x 12 screws and nuts: joining the case halves | |
| 1 | M3 x 20 screw and nylon-insert nut: aircraft pointer | |
| 4 | M3 x 12 screws: horizon bezel to deck | |

**Check the key switch in the shop.** Listings disagree on whether SM1034 stays on or springs back. It must stay on when turned. If it doesn't, use two more ST0335 toggles and set "Power switch hole" to 6.5 mm. SM1030 is an on/off type with a 19.5 mm hole, but its depth isn't listed, so measure it first: there is about 36 mm below the deck.

## Printing

- PLA throughout, except the 21 lenses, which are clear PETG.
- About 1.3 kg of PLA in total, so buy two 1 kg spools. The storage base, bins, lid, console case and crossbar need no supports.
- The lid prints upside down with its two-colour top on the bed. For one colour, leave the lettering as a 0.6 mm recess.
- Two-colour deck without a multicolour printer: print the front of `panel` in sage and change to cream at 3.0 mm height. The runway changes at 4.0 mm.
- Two-colour tiles: print the first 1.6 mm in cream, then change to the tile's colour. The engraved labels then show cream.
- Horizon sky and ground: print the first 1.2 mm in blue or brown, then change to white for the lines.
- Horizon bezel: print it face down. With no multicolour printer, print it all in black and fill the 0.6 mm recesses with white paint.
- Print one tile, one lens and one toggle hole first, to test the fits.

## Wiring

All switches share one ground wire. Each one connects its own pin to ground when on. Use a toggle's centre tag for the pin and one outer tag for ground. Use a multimeter to pick the outer tag that connects when the lever points away from you.

| Nano pin | Goes to |
|---|---|
| D2, D3, D4 | Gear 1/2, 3/4, 5/6 |
| D5, D6, D7, D8 | Flaps 1/2, 2/3, 4/5, 5/6 |
| D9, D10, D11 | Brakes 2, 4, 6 |
| D12 | 470 ohm resistor, then the strip's DIN |
| 5V | Switched battery + |
| GND | Battery -, strip GND, all switch grounds |

Power path:

```
battery + -> fuse -> left key switch -> right key switch -> Nano 5V and strip 5V
battery - -----------------------------------------------------> Nano GND and strip GND
```

Both players must switch on before anything lights. Fit the capacitor across the strip's 5V and GND, with its stripe to GND.

LED strip: from one roll, cut two pieces of 7 LEDs, one piece of 5, and 11 single LEDs. Cut only at the marked copper pads. Follow the arrows on the strip:

```
D12 -> LEFT  (7),  arrows pointing away from the players
    -> ARC   (11 singles), left to right along the bottom of the horizon
    -> RIGHT (7),  arrows pointing toward the players
    -> BRAKE (5),  arrows pointing away from the players
```

Join the pieces with three wires each: 5V, data (DOUT to DIN), GND. Peel back any silicone sleeve at the cuts.

**The arc** is the fiddly part, because LED strip can't bend sideways. It adds 10 short joints of three wires each.

1. Drop the bezel on the deck without the backplate and mark the lamp centres through its holes.
2. Take the bezel off. Stick each single LED on its mark, with its long side pointing at the middle of the horizon.
3. Point the first LED's arrow outward, the next inward, and so on. Each joint is then a short hop between neighbours, first at the outer edge, then at the inner edge.
4. Keep the joints under 4 mm tall, and leave the gaps between LEDs clear for the bezel's ribs.
5. Bring the wires up through the left hole in the deck and back down through the right one.
6. Test all 11 before you screw the bezel on.

### Before you power it

1. With no batteries in, check that + and - are not shorted.
2. Fit the fuse close to the battery holder. Some buyers have reported this holder getting hot, so if yours warms up, take the cells out at once.
3. **Never connect USB while the key switches are on.** Both would feed the 5V line at the same time.
4. Use alkaline or NiMH AA cells. Never fit lithium 14500 cells, which are the same size but about three times the voltage.

## Firmware

Install "Adafruit NeoPixel" from the Arduino Library Manager, open `firmware/tandem/tandem.ino`, choose Arduino Nano, and upload. If the upload fails, try the "Old Bootloader" processor option.

At power-on a white dot runs through all 30 LEDs, including six behind the deck that have no window. A gap shows where a joint is bad.

| Lamp | Meaning |
|---|---|
| Green | Gear or flap set |
| Amber | Brake set |
| Blinking red | Flap or brake set out of order |
| Blue on the speed arc | Lower speed marker, starts between 4 and 5 |
| Orange on the speed arc | Upper speed marker, starts between 8 and 9 |
| Red on the brake scale | Brake marker: between 2 and 3, between 4 and 5, then past 6 |

## Assembly

1. Glue the tiles into their seats. Push the lenses up from under the deck.
2. Fit the 10 toggles and the two key switches.
3. Bolt the two case halves together, and set both deck halves face down on a towel.
4. Stick the LED strip to the three bars with the LEDs facing the deck. Screw the bars on. The brake strip goes on the middle of the long centre bar, which also ties the deck halves together.
5. Solder the switches and strips, and test everything on the bench.
6. Seat the Nano on its two blocks, with its USB socket at the front opening. Hold it with a little hot glue.
7. Stick the battery holder to the hatch, pass its leads up, and screw the hatch on from below.
8. Drop the four track guides onto the pegs in the case. Keep all wiring below them.
9. Fit the horizon: glue the sky and ground onto the backplate, lines up. Set it over the arc wiring, lower the bezel over it, and drive the 4 bezel screws gently into the deck. Add the aircraft with the M3 x 20 screw, nut underneath. Tighten until it turns but stays where you leave it.
10. Slide a track strip through each guide before you close the case. Then lower the deck and fit the 9 screws gently, since they cut their own thread.
11. Bolt the two storage base halves together through the side brackets. Glue the tie plate into the step in the floor, across the joint.
12. Bolt the two lid halves together. Run a little glue along the joint.
13. Screw the 8 latch pins into the lid and base. Leave about 3.5 mm between each boss (or the lid) and the screw head.
14. Fit the 4 latches to the console with the M3 x 16 screws, nuts inside. Tighten until they turn but stay put. Do this before step 10 closes the deck.
15. Stick the 4 rubber feet under the console so they line up with the round sockets in the token bins. Trim them if they are wider than 13 mm.

## Packing it away

Closed, it is about 217 mm wide over the latch screws, 296 mm long and 108 mm tall.

1. Turn both keys off and take them out. The lid won't fit with the keys in.
2. Slide out the track strips.
3. Lift the runway plates by their finger holes, lift out the crossbar, and lay the boards, booklets, screens and strips flat in the base.
4. Put back the crossbar and the runway plates. Small flat things such as cards can go in the space under the plates.
5. Put dice, planes, tokens and keys in the token bins. Tokens wider than 19 mm go under the runway plates instead.
6. Set the console on the base with its feet in the sockets. Its underside covers the bins.
7. Put the lid on and turn the four latches upright.

Carry it from underneath, not by the lid. The latches haven't been load tested. For storing it on its side, add a strap.

During play the upturned lid is a tray for spare tokens.

## How it covers the rules

Checked against the publisher's Landing Procedure and Flight Log booklets (June 2023).

| Game element | On Tandem |
|---|---|
| Axis, one die each, mandatory | Two TILT spaces marked MUST. Aircraft pointer has 2 safe marks each side, then an X. The aircraft turns and the horizon stays still, so the arrow points to the player with the higher die |
| Engines, one die each, mandatory | Two THRUST spaces marked MUST, lit speed arc from 2 to 12 |
| Radio | 1 pilot space, 2 copilot spaces |
| Landing gear, any order | 1/2, 3/4, 5/6. Blue marker goes from 4-5 up to 7-8 |
| Flaps, in order | 1/2, 2/3, 4/5, 5/6. Orange marker goes from 8-9 to past 12 |
| Brakes, in order | 2, 4, 6, with their own 2 to 6 scale. Red marker starts dark, then 2-3, 4-5, past 6 |
| Concentration | 3 FOCUS spaces for either player, 3 coffee spots |
| Reroll tokens | A spot at the top left, and a spare at the top right |
| Approach and altitude strips | Slide toward you through the POSITION and ALTITUDE windows |

| Module | Where it goes |
|---|---|
| Traffic die, intern tokens, planes | Token bins |
| Special ability cards | Under the runway plates |
| Kerosene, kerosene leak | Its own board, left of the console |
| Wind | Its own ring, right of the console. Add its number to your speed yourself |
| Intern | Its own board, in front of the console |
| Turns | Read the tilt pointer against the POSITION window |
| Real-time | Use a phone timer |
| Ice brakes | **Not lit.** Its board can't lie flat over the raised brake spaces, so put it beside the console, use the game's own red marker and ignore the brake scale |

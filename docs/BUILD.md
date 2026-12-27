# Building Tandem

## Measure first

The model guesses these sizes. **Measure your lid and your parts first.** If something differs, change the named setting in the model.

The console and its storage tray replace the bottom half of the box. The original lid goes over them.

| Measure | Model needs or uses |
|---|---|
| Inside of the box lid | at least 246 x 177 mm. The lid's height doesn't matter |
| All track strips, split into two side-by-side stacks | each stack up to 21 mm thick and 238 mm long |
| Module boards, rulebooks and Flight Log, stacked on the strips | up to about 6 mm thick, 104 mm wide and 240 mm long |
| Alarm tokens | up to 49 x 31 mm |
| Token bays | 31 mm wide and 17.6 mm deep |
| Width of the game's track strips | up to 52 mm |
| Thickness of the track strips | up to 1.9 mm |
| Length of one space on a strip | 29 mm (36 mm shows) |
| Your dice | 16 mm (setting: Dice size) |
| Coffee tokens | up to 16.5 mm (setting: Coffee token spot) |
| Reroll tokens | up to 21 mm (setting: Reroll token spot) |
| Toggle switch | bush up to 6.4 mm across, no more than 14 mm deep under the panel with tags, no more than 16 mm tall above it with the lever |
| Key switch | 12.2 mm hole, face up to 15 mm wide and 2.4 mm thick, nut up to 15 mm |
| 3 x AAA holder | up to 51 x 39 x 14.5 mm |
| LED spacing on the strip | 16.67 mm (60 per metre) |
| LED strip thickness, with its sleeve | 3.5 mm |

If your cards are thicker, raise the settings **Well depth** and **Height** by the same amount. The lid then sits higher by that much.

Anything wider than 104 mm won't fit the well. Lay it on top of the runway cover, under the lid.

## Shopping list

See [SHOPPING.md](SHOPPING.md).

## Printing

- You need a printer with a 256 mm bed. The deck and case are single pieces 243 mm long.
- About 500 g of PLA, plus 4 g of clear PETG for the 24 lenses. Nothing needs supports. The case bridges up to 50 mm above the two track lanes, and the token bays bridge up to 32 mm.
- Two-colour deck without a multicolour printer: print `panel` in sage and change to cream at 3.0 mm height.
- Two-colour tiles: print the first 1.6 mm in cream, then change to the tile's colour. The engraved labels then show cream.
- Horizon sky and ground: print the first 1.2 mm in blue or brown, then change to white for the lines.
- Horizon bezel: with no multicolour printer, print it all in black and fill the 0.6 mm recesses with white paint.
- Print one tile and one lens first, to test the fits.

## Wiring

All switches share one ground wire. Each one connects its own pin to ground when on. Use a toggle's centre tag for the pin and one outer tag for ground. Use a multimeter to pick the outer tag that connects when the lever is where you want ON to be. The other tag is spare.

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

LED strip: from one roll, cut one piece of 6 LEDs, one of 7, one of 5, and 11 single LEDs. Cut only at the marked copper pads. Follow the arrows on the strip:

```
D12 -> LEFT  (6),  arrows pointing away from the players
    -> ARC   (11 singles), left to right along the bottom of the horizon
    -> RIGHT (7),  arrows pointing toward the players
    -> BRAKE (5),  arrows pointing away from the players
```

Join the pieces with three wires each: 5V, data (DOUT to DIN), GND. Peel back any silicone sleeve at the cuts.

**The arc** is the fiddly part, because LED strip can't bend sideways. It adds 10 short joints of three wires each.

1. Hold the arc carrier under the deck with its three screws and mark the lamp centres through the holes.
2. Take it off. Stick each single LED on its mark, with its long side pointing at the middle of the horizon.
3. Point the first LED's arrow outward, the next inward, and so on. Each joint is then a short hop between neighbours, first at the outer edge, then at the inner edge.
4. Keep the joints lower than the LEDs, so the carrier still fits under the deck.
5. Test all 11 before you screw the carrier on.

### Before you power it

1. With no batteries in, check that + and - are not shorted.
2. Fit the fuse close to the battery holder. If the holder warms up, take the cells out at once.
3. **Never connect USB while the key switches are on.** Both would feed the 5V line at the same time.
4. Use alkaline or NiMH AAA cells. Never fit lithium 10440 cells, which are the same size but about three times the voltage.

## Firmware

Install "Adafruit NeoPixel" from the Arduino Library Manager, open `firmware/tandem/tandem.ino`, choose Arduino Nano, and upload. If the upload fails, try the "Old Bootloader" processor option.

At power-on a white dot runs through all 29 LEDs, including five behind the deck that have no window. A gap shows where a joint is bad.

| Lamp | Meaning |
|---|---|
| Green | Gear or flap set |
| Amber | Brake set |
| Blinking red | Flap or brake set out of order |
| Blue on the speed arc | Lower speed marker, starts between 4 and 5 |
| Orange on the speed arc | Upper speed marker, starts between 8 and 9 |
| Red on the brake scale | Brake marker: between 2 and 3, between 4 and 5, then past 6 |

## Assembly

1. Glue the tiles into their seats. Push the lenses up from under the deck: 13 short ones, and 11 tall ones for the arc.
2. Glue the sky and ground into the round seat. Lay the bezel on the deck.
3. Fit the arc carrier under the deck, and drive the three M3 x 10 bezel screws gently down through the bezel and deck into the carrier, where they cut their own thread.
4. Fit the aircraft with an M3 x 10 screw and a nylon-insert nut underneath. Tighten until it turns but stays where you leave it.
5. Fit the 10 toggles with their own nuts, levers moving left and right. On the left edge, gear and brake switches alternate, each beside its own lamp.
6. Stick each LED strip to its bar, LEDs facing the deck. The 6-LED bar goes on the left, the 7-LED bar on the right, the 5-LED bar in the middle. Screw them on with M3 x 12 screws and nuts.
7. Glue the two lane covers onto the ledges in the case, low wall at the back. Check that a track strip slides freely underneath before the glue sets.
8. Fit the two key switches through the front edge.
9. Seat the Nano on its two blocks, with its USB socket at the front opening. Hold it with a little hot glue.
10. Solder the switches, strips, fuse and power wires, and test everything with the deck lying beside the case. Keep the wires off the lane covers' openings and out of the battery bay.
11. Stick the battery holder to the hatch, with its leads inside the case. Fix the hatch with two countersunk M3 x 8 screws. Their heads must sit flush.
12. Lower the deck and fit the 9 M3 x 10 screws gently, since they cut their own thread.

13. Glue the two token bays to the sides of the storage well, tops level. Do it with the tray sitting on the console, so it dries at the right height, and keep glue off the console.

In play, lay the runway cover on the table behind the console. Put each track strip in its groove and slide it toward you under the console. The current space shows in the cutout at the back corner. Lift or remove its planes before you move it on, as the rules already require.

## Packing it away

The console becomes the bottom of the box, and your original lid goes on top.

1. Turn both keys off and take them out.
2. Put the tray on the console. It straddles the switches and the horizon.
3. Lay the track strips in the middle well in two stacks, then the module boards and booklets on top.
4. Put dice in the two back corners: five on the left, four on the right. Tokens and keys go in the other bays.
5. Lay the runway cover on top, then fit the original lid.

The closed box is about 63 mm high. The lid stops about 11 mm above the table, so a band of the console shows below it. Carry it with a hand underneath or a strap around it, because the lid sits loosely over the console and nothing latches. The unused bottom half of your box isn't needed.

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
| Reroll tokens | Two spots behind the horizon |
| Approach and altitude strips | Slide toward you under the console. The current space shows at the POSITION and ALTITUDE corners |

| Module | Where it goes |
|---|---|
| Traffic die | With the other dice, in a back corner |
| Intern tokens, planes | Token bays |
| Special ability cards | In the storage well |
| Kerosene, kerosene leak | Its own board, left of the console |
| Wind | Its own ring, right of the console. Add its number to your speed yourself |
| Intern | Its own board, in front of the console |
| Turns | Read the tilt pointer against the POSITION space |
| Real-time | Use a phone timer |
| Ice brakes | **Not lit.** Its board can't lie flat over the raised brake spaces, so put it beside the console, use the game's own red marker and ignore the brake scale |

### Turbulence expansion

Checked against the publisher's Turbulence rulebook (August 2024). It needs no change to the wiring or firmware.

| Expansion item | On Tandem |
|---|---|
| 10 approach and 2 altitude tracks (A to D) | Slide under the console like the base game's strips |
| Altitude 5000, Total Trust, Turbulence, Bad Visibility | Rules printed on the strips. Nothing to add |
| Alarms | The game's own alarm board and tokens, beside the console. Stored in the well and the token bays |
| Penguin tokens | Stand on the strips in place of planes. Stored in the token bays |
| TER Lajes, engines out | Intern tokens go on the two THRUST spaces |
| WAW Warsaw, gear stuck | Intern tokens go on the GEAR spaces. Leave the gear switches off, so the blue marker stays between 4 and 5 |
| NZIR Ice Runway | Turn the game's wind ring around, as the rulebook shows |
| 2 spare switches | Not needed. Stored in the token bays |

While an alarm is active, its switches and lights still work, so the players must remember not to use them.

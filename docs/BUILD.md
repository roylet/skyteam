# Building Tandem

## Measure first

The model guesses these sizes. Check them against the real parts, then change the named setting in the model if they differ.

| Measure | Model uses | Setting |
|---|---|---|
| Your dice | 16 mm | Dice size |
| Width of the game's track strips | fits up to 56 mm | Track strip lane width |
| Length of the longest track strip | fits up to 220 mm | Length of each half |
| Toggle switch thread | 6.5 mm hole | Toggle bush hole |
| Toggle body and tags, below the panel | 14 mm | case height |
| LED spacing on the strip | 16.67 mm (60 per metre) | LED strip pitch |
| LED strip thickness, with its sleeve | 3.5 mm | LED strip thickness |
| 3 x AA holder | 58 x 48 x 15 mm | battery hatch and case opening |

Dice size and LED pitch each appear in several parts, so change them everywhere together.

## Shopping list

Catalogue numbers are Jaycar's. Check stock and price before you go.

| Qty | Part | Cat. no. |
|---|---|---|
| 1 | Arduino-compatible Nano | XC4414 |
| 1 | WS2812B LED strip, 2 m, 120 LEDs (25 used) | XC4390 |
| 12 | SPDT miniature toggle, solder tag | ST0335 |
| 1 | 3 x AA flat holder with leads | PH9274 |
| 1 | Inline fuse holder and 500 mA fuse | |
| 1 | 470 ohm resistor | |
| 1 | 470 uF electrolytic capacitor, 10 V or more | |
| | Light hook-up wire, heatshrink, solder | |
| 6 | Rubber feet, about 12 mm wide and 4 mm tall | |
| 8 | M3 x 10 screws: deck to case | |
| 2 | M3 x 10 screws: battery hatch | |
| 12 | M3 x 10 screws: runway to trestles | |
| 8 | M3 x 12 screws and nuts: LED bars | |
| 4 | M3 x 12 screws and nuts: joining the case halves | |
| 1 | M3 x 12 screw and nylon-insert nut: tilt pointer | |

## Printing

- PLA throughout, except the 21 lenses, which are clear PETG.
- About 575 g of PLA in total. No supports needed in the orientations given.
- Two-colour deck without a multicolour printer: print the front of `panel` in sage and change to cream at 3.0 mm height. The runway changes at 4.0 mm.
- Two-colour tiles: print the first 1.6 mm in cream, then change to the tile's colour. The engraved labels then show cream.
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
battery + -> fuse -> left power toggle -> right power toggle -> Nano 5V and strip 5V
battery - -----------------------------------------------------> Nano GND and strip GND
```

Both players must switch on before anything lights. Fit the capacitor across the strip's 5V and GND, with its stripe to GND.

LED strip: cut 7, 11 and 7 LEDs at the marked copper pads. Follow the arrows on the strip:

```
D12 -> LEFT  (7),  arrows pointing away from the players
    -> SPINE (11), arrows pointing toward the players
    -> RIGHT (7),  arrows pointing away from the players
```

Join the pieces with three wires each: 5V, data (DOUT to DIN), GND. Peel back any silicone sleeve at the cuts.

### Before you power it

1. With no batteries in, check that + and - are not shorted.
2. Fit the fuse close to the battery holder. Some buyers have reported this holder getting hot, so if yours warms up, take the cells out at once.
3. **Never connect USB while the power toggles are on.** Both would feed the 5V line at the same time.
4. Use alkaline or NiMH AA cells. Never fit lithium 14500 cells, which are the same size but about three times the voltage.

## Firmware

Install "Adafruit NeoPixel" from the Arduino Library Manager, open `firmware/tandem/tandem.ino`, choose Arduino Nano, and upload. If the upload fails, try the "Old Bootloader" processor option.

At power-on a white dot runs through all 25 LEDs, including four behind the deck that have no window. A gap shows where a joint is bad.

| Lamp | Meaning |
|---|---|
| Green | Gear or flap set |
| Amber | Brake set |
| Blinking red | Flap or brake set out of order |
| Blue on the speed tape | Lower speed marker, starts between 4 and 5 |
| Orange on the speed tape | Upper speed marker, starts between 8 and 9 |
| Red on the speed tape | Brake marker. Blinks in turn with blue if they share a lamp |

## Assembly

1. Glue the tiles into their seats. Push the lenses up from under the deck.
2. Fit the 12 toggles, then the two token trays.
3. Bolt the two case halves together, and set both deck halves face down on a towel.
4. Stick the LED strip to the three bars with the LEDs facing the deck. Screw the bars on. The spine bar also ties the deck halves together.
5. Solder the switches and strips, and test everything on the bench.
6. Seat the Nano on its two blocks, with its USB socket at the front opening. Hold it with a little hot glue.
7. Stick the battery holder to the hatch, pass its leads up, and screw the hatch on from below.
8. Fit the tilt pointer. Tighten its nut until it turns but stays where you leave it.
9. Lower the deck and fit the 8 screws. Don't overtighten, since they cut their own thread.
10. Screw the runway halves to the trestles and drop in the two pointers. Put the track strips in the lanes, and slide the pointers along instead of moving the strips.

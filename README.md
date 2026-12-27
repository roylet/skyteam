# Tandem

An original two-seat dice console: 3D-printed, lit by an addressable LED strip, and wired by hand with no PCB.
A storage tray stacks on the console and the original game lid closes over both, holding the base game and the Turbulence expansion.

![In play, with the storage tray in the upturned lid](docs/layout.png)

![Packed, with the runway cover and lid off](docs/packed.png)

It has the spaces a two-player landing dice game needs, in its own layout and style.

- `docs/SHOPPING.md`: what to buy
- `docs/BUILD.md`: printing, wiring, assembly
- `print/`: 3MF plates, laid out for a 256 mm bed (largest part 243 x 176 mm)
- `model/project/`: the editable 3D model, as text files for the 3D Builds artifact
- `model/generate.py`: writes the model's part and assembly files (`python3 model/generate.py model/project`)
- `firmware/tandem/`: Arduino Nano sketch
- `firmware/test/`: PC test of the lamp rules

This is a fan project. It isn't affiliated with any game publisher and contains no game artwork. You need your own copy of the game, its dice and its track strips.

Nothing here has been built yet. Read "Measure first" in the build guide before you print.

# Tandem

An original two-seat dice console: 3D-printed, lit by an addressable LED strip, and wired by hand with no PCB.
It closes into a box that is meant to hold the whole game: the runway is the storage base, the console stacks on it, and a lid covers the switches.

![Horizon and speed arc](docs/horizon.png)

![Closed box](docs/closed-box.png)

It has the spaces a two-player landing dice game needs, in its own layout and style.

- `docs/SHOPPING.md`: what to buy
- `docs/BUILD.md`: printing, wiring, assembly
- `print/`: 3MF plates, laid out for a 256 mm bed (largest part 206 x 154 mm)
- `model/project/`: the editable 3D model, as text files for the 3D Builds artifact
- `model/generate.py`: writes the model's part and assembly files (`python3 model/generate.py model/project`)
- `firmware/tandem/`: Arduino Nano sketch
- `firmware/test/`: PC test of the lamp rules

This is a fan project. It isn't affiliated with any game publisher and contains no game artwork. You need your own copy of the game, its dice and its track strips.

Nothing here has been built yet. Read "Measure first" in the build guide before you print.

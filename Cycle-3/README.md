# Cycle 3 — Modules and Packages

These exercises demonstrate Python's built-in modules and how to organize reusable functions into packages.

## Main programs

- [BuildIn.py](BuildIn.py) — uses the math, random, and datetime modules; prompts for a number to calculate its square root.
- [Package.py](Package.py) — imports shape functions from the local graphics package and prompts for dimensions to calculate areas, perimeters, surface areas, and volumes.

## Package structure

The local package used by Package.py is in the [graphics](graphics/) folder:

- [graphics/rectangle.py](graphics/rectangle.py) — rectangle area and perimeter functions.
- [graphics/circle.py](graphics/circle.py) — circle area and perimeter functions.
- [graphics/_3D_graphics/cuboid.py](graphics/_3D_graphics/cuboid.py) — cuboid surface area and volume functions.
- [graphics/_3D_graphics/sphere.py](graphics/_3D_graphics/sphere.py) — sphere surface area and volume functions.
- [graphics/import_star_example.py](graphics/import_star_example.py) — example of importing package contents with a wildcard.

## Run a program

Run these commands from the Cycle-3 folder so Package.py can find the local graphics package:

```bash
python3 BuildIn.py
python3 Package.py
```

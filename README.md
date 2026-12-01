# calculator: a simple setuptools project

## Files
- setup.py                  : tells setuptools how to build the package
- calculator/__init__.py    : marks the folder as a Python package
- calculator/operations.py  : the math functions
- calculator/main.py        : the program that runs when you type `calc`

## Commands
    python3 setup.py build      # copies the package into build/
    python3 setup.py sdist      # makes dist/calculator-1.0.0.tar.gz
    python3 setup.py install    # installs it, then run: calc

import sys
import pathlib

try:
    licznik = 0
    if len(sys.argv) == 2:
        if pathlib.Path(sys.argv[1]).suffix == ".py":
            with open(sys.argv[1], "r") as file:
                lines = file.readlines()
            for line in lines:
                if not line.strip():
                    continue
                elif line.lstrip().startswith("#"):
                    continue
                else:
                    licznik = licznik + 1
            print(licznik)
        else:
            sys.exit("Not a Python file")
    elif len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
except FileNotFoundError:
    sys.exit("File does not exist")


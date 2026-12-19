import sys
import csv
from tabulate import tabulate
import pathlib

pizza_menu = []


if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")
if pathlib.Path(sys.argv[1]).suffix != ".csv":
    sys.exit("Not a CSV file")

try:
    with open(sys.argv[1]) as file:
        reader = csv.reader(file)
        headers = next(reader) #tutaj wyciany jest 1 wiersz z reader ale na dole masz latwiejsza metode
        for row in reader:
            pizza_menu.append({headers[0]: row[0], headers[1]: row[1], headers[2]: row[2]})
        print(tabulate(pizza_menu, headers="keys", tablefmt="grid"))
except FileNotFoundError:
    sys.exit("File does not exist")

# 1000x razy krotsza opcja with

# open(sys.argv[1]) as file:

# rows = list(csv.reader(file))

# print(tabulate(rows[1:], rows[0], tablefmt="grid"))
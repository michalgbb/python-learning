import sys
import csv

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

after = []

try:
    with open(sys.argv[1], newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            after.append({"name": row["name"], "house": row["house"]})


    

    with open(sys.argv[2], "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for row in after:
            first = row["name"].split(", ")[1]
            last = row["name"].split(", ")[0]
            house = row["house"]
            writer.writerow({"first": first, "last": last, "house": house})

except FileNotFoundError:
    sys.exit(f"Could not read {sys.argv[1]}")
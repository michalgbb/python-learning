import sys
from PIL import Image, ImageOps
import pathlib

extension = [".jpg", ".png", ".jpeg"]

if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
if len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")
if pathlib.Path(sys.argv[1]).suffix.lower() not in extension:
    sys.exit("Invalid input")
if pathlib.Path(sys.argv[2]).suffix.lower() not in extension:
    sys.exit("Invalid output")
if pathlib.Path(sys.argv[2]).suffix.lower() != pathlib.Path(sys.argv[1]).suffix.lower():
    sys.exit("Input and output have different extensions")


try: 
    shirt = Image.open("shirt.png") #pobierasz docelowy rozmiar
    photo = ImageOps.fit(Image.open(sys.argv[1]), shirt.size) #skaluje i przycina zdjęcie do wymiarów koszulki.
    photo.paste(shirt, shirt) #nakłada koszulkę, używając jej kanału alfa jako maski (bez drugiego shirt stracisz przezroczystość).
    photo.save(sys.argv[2]) #zapisuje zdjecie jako nowy plik podany w argv
   
except FileNotFoundError:
    sys.exit("Input does not exist")

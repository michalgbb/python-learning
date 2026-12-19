spacecraft = {"name": "Moon", "distance": "384 400"}

print(spacecraft)
#wyswietla konkrtena wartosc
print(spacecraft["name"])
#lub wyswietl pozycje 1

#dodaje kolejny klucz + wartość
spacecraft["color"] = "white"
spacecraft["color"] = "black"
#wyświetla cały słownik - dict
print(spacecraft)
print(spacecraft.keys())
print(spacecraft.values())


# for name in spacecraft:
#     print(name)


for n in spacecraft:
    print(f"{n} key<--->value {spacecraft[n]}")


for n in spacecraft:
    print(n)    
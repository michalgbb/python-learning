students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append({"name": name, "house": house})

print(students)

def get_name(student):
    return student["name"]


for student in sorted(students, key=get_name):
    print(f"{student['name']} is in {student['house']}")







# names = []

# for _ in range(3):
#     names.append(input("Podaj imie "))

# for name in sorted(names):
#     print(f"Hello, {name}")

# for name in names:
#     print(f"Hello, {name}")


# lista = ["a", 1, 3 ]

# print(lista)
# print(lista[0], lista[1])

# for n in lista:
#     print(f'{n}', end=" ")
#     print()
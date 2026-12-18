# nume = []

# with open("name.txt", "a") as file:
#     for _ in range(3):
#         file.write(f"{input("What's your name? ")}\n")

with open("name.txt", "r") as file:
    for line in file:
        print(f"hello, {line}", end="")

    
    
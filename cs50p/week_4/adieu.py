import inflect


def main():
    list_names = []
    p = inflect.engine()

    while True:
        try:
            name = input("Name: ")
            list_names.append(name) 
            
        except EOFError: 
            break
    
    text = p.join(list_names)
    print()
    print(f"Adieu, adieu, to {text}")

main()
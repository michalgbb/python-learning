import random

def main():
    lvl = get_level()

    score = 0

    for _ in range(10):
        tries = 0
        x = generate_integer(lvl) 
        y = generate_integer(lvl) 
        
        while tries < 3:
            try:
                z = int(input(f"{x} + {y} = "))

                if z == x + y:
                    score = score + 1
                    break
                else:
                    raise ValueError
                
            except ValueError:
                    print("EEE")
                    tries = tries + 1
        if tries == 3:
            print(f"{x} + {y} = {x + y}")
        
    print(f"Score: {score}")

def get_level():
    while True:
        try:
            n = int(input("Level: "))
            if n not in [1, 2, 3]:
                raise ValueError
            else:
                return n
        except ValueError:
            continue
    
def generate_integer(level):
    
    if level == 1:
        a, b = 0, 9
    elif level == 2:
        a, b = 10, 99
    elif level == 3:
        a, b = 100, 999

    n = random.randint(a, b)
    return n
    
if __name__ == "__main__":
    main()

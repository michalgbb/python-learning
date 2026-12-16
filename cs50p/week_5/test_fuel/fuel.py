def main():

    while True:
        fuel = input("Fraction : ")
        level = convert(fuel)
        print(gauge(level))
        
def gauge(level):    
    if level <= 1:
        return f"E"
    elif 1 < level < 99:
        return f"{level}%"
    elif level >= 99:
        return "F"


def convert(fuel):

            x, y = fuel.split("/")
            x = int(x)
            y = int(y)

            if y == 0:
                raise ZeroDivisionError
            if x > y:
                 raise ValueError
            elif x < 0:
                 raise ValueError
            else:
                return round(x / y * 100)
         

if __name__ == "__main__":
    main()
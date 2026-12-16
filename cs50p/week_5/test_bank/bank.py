def main():

    msg = input("Greeting: ")
    print(value(msg))

def value(msg):

  
    if msg.lower().startswith("hello"):
        return 0
    elif msg.lower().startswith("h"):
        return 20
    else:
        return 100

if __name__ == "__main__":
    main()
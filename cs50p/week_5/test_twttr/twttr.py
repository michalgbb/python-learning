def main():
    
    words = input("Input: ")
    print(shorten(words))

def shorten(words):
    name = ""
    for word in words:
        
        if word in "aeiouAEIOU":
            name += ""
        else:
            name += word 
    return f"{name}"

if __name__ == "__main__":
    main()
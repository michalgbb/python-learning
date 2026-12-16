def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    count = False
    
    if len(s) >= 2 and len(s) <= 6 and s[0:2].isalpha() and s.isalnum():   
        
        for letter in s:
            # Sprawdzamy zero i jezeli wystepuje zmieniamy przelącznik
            if letter == "0" and count == False:
                count = True
                return False
            # Pojawienie się liczby i włączenie przełącznika
            elif letter.isdigit():
                count = True
            # Pojawienie się litery włączonym przełączniku (liczbie)
            elif letter.isalpha() and count == True:
                return False         
        
        return True       
   
    return False
if __name__ == "__main__":
    main()
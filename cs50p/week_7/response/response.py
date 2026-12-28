import validators

def main():

    email_validator(input("Input: "))
    
def email_validator(s):
    if validators.email(s):
        print("Valid")
    else:
        print("Invalid")
    

main()
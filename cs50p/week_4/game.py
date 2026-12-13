import random

def random_int(level):
    while True:
        if level.isdigit() and int(level) > 0:
            random_num = random.randint(1, int(level))
            return random_num
        else :
            level = input("Level: ")

def check_number(x2):
    while True:
        if x2.isdigit() and int(x2) > 0:
            x2 = int(x2)
            return x2
        else :
            x2 = input("Guess: ")


def main():

    level = input("Level: ")
    random_num = random_int(level)
    
    while True:

        number = input("Guess: ")
        number = check_number(number)

        if random_num == number:
            print("Just right!")
            return   
        elif random_num > number:
            print("Too small!")
        elif random_num < number:
            print("Too large!")
            
main()
import random

coin = random.choice(["head", "tails"])
print(coin)

number = random.randint(1,10)
print(number)

cards = ["A", "B", "C"]
random.shuffle(cards)
for card in cards:
    print(card)

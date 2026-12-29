import random
number = random.randint(1, 10)
guess = int(input("enter a number between 1 and 10: "))
if guess == number:
    print("you won")
else:
    print(f"you lost, The number was {number}.")
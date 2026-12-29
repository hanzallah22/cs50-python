import random
y=random.randint(1,25)
for i in range(5):
    x=int(input("enter the guess"))
    if x==y:
        print("correct!")
        break
    elif x>y:
        print("too high!")
    elif x<y:
        print("too low!")
else:
    print("the guess was:",y)

         
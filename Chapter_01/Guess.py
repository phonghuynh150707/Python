import random
result = random.randint(1,1000)
guess = int(input("GUESS A NUMBER FROM 1 TO 1000: "))
while guess != result:
    if guess < result:
        print("Lower, Let's guess higher!")
        guess = int(input("Guess again: "))
    else:
        print("Higher, let's guess Lower!")
        guess = int(input("Guess again: "))
print("Congratulation!, You're right")

import random

number = random.randint(1, 100)
tries = 0

print("I'm thinking of a number from 1 to 100.")

while True:
    guess = int(input("Your guess: "))
    tries += 1

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print("Correct! You got it in", tries, "tries.")
        break

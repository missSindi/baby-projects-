import random
secret_number = random.randint(1, 10)
print("Welcome to Guess My Number!")
print("I am thinking of a number between 1 and 10.")
guess = int(input("Take a guess: "))
if guess == secret_number:
    print("You got it!")
while guess != secret_number:
    if guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    guess = int(input("Try again: "))
print("🎉 You guessed it!")
import random

secret_number = random.randint(1, 10)

print("Welcome to Guess My Number!")
print("I am thinking of a number between 1 and 10.")

guess = int(input("Take a guess: "))

while guess != secret_number:
    if guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")

    guess = int(input("Try again: "))

print("🎉 You guessed it!")

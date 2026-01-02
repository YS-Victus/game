import random

secret_number = random.randint(1, 30)
attempts = 0

print("🎯 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 30.")

while True:
    guess = input("Enter your guess: ")

    if not guess.isdigit():
        print("❌ Please enter a valid number.")
        continue

    guess = int(guess)
    attempts += 1

    if attempts == 5:
        print("❌You Fail to guess the right number.")
        break
    elif guess < secret_number:
        print("⬇ Too low!")
    elif guess > secret_number:
        print("⬆ Too high!")
    else:
        print(f"🎉 Correct! You guessed it in {attempts} tries.")
        break

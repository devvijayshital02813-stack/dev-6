# Guess the Number Game in Python

import random

def guess_game():
    print("===== Guess the Number Game =====")
    print("I'm thinking of a number between 1 and 100...\n")

    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Enter your guess (or type 'exit' to quit): ")
        if guess.lower() == "exit":
            print("👋 Goodbye! The number was:", number)
            break

        if not guess.isdigit():
            print("❌ Please enter a valid number.\n")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            print("Too low! Try again.\n")
        elif guess > number:
            print("Too high! Try again.\n")
        else:
            print(f"🎉 Correct! The number was {number}.")
            print(f"You guessed it in {attempts} attempts.")
            # Wait for user to press Enter before closing
            input("Press Enter to exit...")
            break

guess_game()

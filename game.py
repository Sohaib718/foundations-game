# I acknowledge the use of ChatGPT to help create this code.
# Simple number guessing game for Assessment 2 (Foundations of Programming & Software Engineering)

import random

def play_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 50. You have 6 attempts.")
    secret = random.randint(1, 50)
    attempts = 6

    for attempt in range(1, attempts + 1):
        while True:
            guess = input(f"Attempt {attempt}/{attempts}. Enter your guess: ")
            if not guess.isdigit():
                print("Please type a number (1-50).")
                continue
            guess = int(guess)
            if 1 <= guess <= 50:
                break
            print("Choose a number between 1 and 50.")

        if guess == secret:
            print(f"Nice! You guessed it in {attempt} attempts. 🎉")
            return True
        elif guess < secret:
            print("Too low.")
        else:
            print("Too high.")

    print(f"Sorry — you've used all attempts. The number was {secret}.")
    return False

def main():
    while True:
        play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again != 'y':
            print("Thanks for playing. Goodbye!")
            break

if __name__ == "__main__":
    main()

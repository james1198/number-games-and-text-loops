#  this program will let the user pick a random number between 1 and 10 to try to guess the secret number.
#  The program will tell the user if they are correct,
#  if the user is incorrect the program will let them guess again until they guess correctly 
# and will give them a hint if they are too high or too low.
#  when the user guesses correctly the program will tell them they are correct and ask if they want to play again.

import random

def guess_number():
    secret_number: int = random.randint(1, 10)

    guess: int = 0

    while guess != secret_number:
        guess_input: str = input("Guess a number between 1 and 10: ").strip()

        if not guess_input.isdigit():
            print("Invalid input. Please enter a number.")
            continue

        guess: int = int(guess_input)
        
        if not 1 <= guess <= 10:
            print("Please enter a number between 1 and 10.")
            continue


        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print("Congratulations! You guessed the correct number.")

    play_again = input("Do you want to play again? (yes/no): ")
    if play_again.lower() == "yes":
        guess_number()
    else:
        print("Thanks for playing!")

guess_number()



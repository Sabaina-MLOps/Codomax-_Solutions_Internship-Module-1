
import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

# Count the number of attempts
attempts = 0

print("Welcome to the Number Guessing Game!")
print("I have selected a number between 1 and 100.")
print("Can you guess the number?")

# Continue the game until the player guesses correctly
while True:

    # Get the player's guess
    guess = int(input("Enter your guess: "))

    # Increase the number of attempts
    attempts += 1

    # Check the player's guess
    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number.")
        print("The secret number was:", secret_number)
        print("You guessed it in", attempts, "attempts.")
        break

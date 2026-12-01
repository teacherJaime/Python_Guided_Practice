import random

# The computer picks a random number from 1 to 100
secret_number = random.randint(1, 100)

# Start the game loop
guess = 0

while guess != secret_number:
    # Get the player's guess and convert it to an integer
    guess = int(input("Guess a number between 1 and 100: "))
    
    # Check the guess
    if guess < secret_number:
        print("Higher! Try again.")
    elif guess > secret_number:
        print("Lower! Try again.")
    else:
        print("You guessed it! Congratulations!")
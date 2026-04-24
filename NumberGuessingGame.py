import random

# Function to run the game
def number_guessing_game():
    print("=== Welcome to the Number Guessing Game! ===")
    print("I have selected a number between 1 and 100.")
    print("Try to guess it!")

    # Generate random number
    number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a valid number!")

# Run the game
if __name__ == "__main__":
    number_guessing_game()
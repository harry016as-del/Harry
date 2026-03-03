import random

def random_game():
    print("Welcome to the Random Number Guessing Game!")
    score = 0
    play_again = 'y'

    while play_again.lower() == 'y':
        number_to_guess = random.randint(1, 100)
        attempts = 0
        guess = None

        while guess != number_to_guess:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts.")
                score += max(0, 100 - (attempts - 1) * 10)

        print(f"Your current score: {score}")
        play_again = input("Do you want to play again? (y/n): ")

    print(f"Thanks for playing! Your final score is: {score}")

if __name__ == '__main__':
    random_game()
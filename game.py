import random

def guessing():
    print("GUESSING NUMBER GAME 😊😊")
    print("\nWelcome to the guessing number app")
    print("\nChoose the level of your choice")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")
    
    try:
        choice = int(input("Enter the level of your choice: "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return 0

    if choice == 1:
        print("Easy level (1-20)")
        number = random.randint(1, 20)
        attempts = 10
        score = 5
    elif choice == 2:
        print("Medium level (1-50)")
        number = random.randint(1, 50)
        attempts = 10
        score = 10
    elif choice == 3:
        print("Hard level (1-100)")
        number = random.randint(1, 100)
        attempts = 10
        score = 20
    else:
        print("Invalid level choice")
        return 0

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Enter a valid number!")
            continue

        if guess == number:
            print("Correct! You win!!")
            print("You earned", score, "points")
            return score
        elif guess < number:
            print("Try again, the number is too low")
        else:
            print("Try again, the number is too high")

        if number % 2 == 0:
            print("HINT: The number is EVEN")
        else:
            print("HINT: The number is ODD")

        attempts -= 1
        print("Attempts left:", attempts)

    print("You lost! The number was:", number)
    return 0

total_score = 0
while True:
    total_score += guessing()
    print("Total score:", total_score)
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing!")
        break
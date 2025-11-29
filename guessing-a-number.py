import random

def game(diff):
    num = random.randint(1, 100)
    while diff > 0:
        gue = int(input("Make a guess."))
        diff -= 1
        if gue < num:
            print(f"Too low. \nAttempt again. \nYou have {diff} attempts left.")
        elif gue > num:
            print(f"Too high. \nAttempt again. \nYou have {diff} attempts left.")
        elif gue == num:
            print("You did it.")
        if diff == 0:
            print("You ran out of guesses. Better luck next time!")
            break

def guess():
    choice = input("Welcome to this number guessing game! \nYou need to guess a number between 1 and 100. \nType 'easy' or 'hard' for respective difficulty. ")
    if choice.lower() == "easy":
        print("Right, you have chosen the easy difficulty. You have 10 guesses.")
        game(10)
    elif choice.lower() == "hard":
        print("Right, you have chosen the hard difficulty. You have 5 guesses.")
        game(5)
    else:
        print("Please enter a valid input.")
        pass

guess()
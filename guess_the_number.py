import random

start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

number_to_guess = random.randint(start, end)
guessed_number = None

while guessed_number != number_to_guess:
    guessed_number = int(input("Guess the number: "))

    if guessed_number < number_to_guess:
        print("Too low, try again!")
    elif guessed_number > number_to_guess:
        print("Too high, try again!")
    else:
        print("Congratulations, you've guessed the number correctly!")

        yes_no = input("Do you want to play again? (yes/no): ").lower()
        if yes_no == "yes":
            number_to_guess = random.randint(start, end)
            guessed_number = None
        else:
            break

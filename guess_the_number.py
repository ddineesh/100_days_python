import random

EASY_LEVEL_TURNS =3
HARD_LEVEL_TURNS = 5


def check_answer(user_input, random_number_by_computer):
    if user_input == random_number_by_computer:
        print("Correct Answer! ")
    if user_input > random_number_by_computer :
        print("Your guess is too high, guess again")
    if user_input < random_number_by_computer:
        print("Your guess is too low, guess again")

def set_difficulty():
    level = input("Enter a difficulty level 'easy' or 'hard': ")
    if level == "easy":
        return EASY_LEVEL_TURNS
    else:
        return HARD_LEVEL_TURNS


print("Welcome to the Guess The Number")
print("I'm thinking of a number between 1 and 100")
random_number = random.randint(1,100)

turns = set_difficulty()
print(" you have remaining {} turns left".format(turns))

while turns > 0:
    #let the user guess the no
    user_guess = int(input("Enter a guess: "))
    turns -= 1
    check_answer(user_guess, random_number)
    print(" you have remaining {} turns left".format(turns))
print(f"The correct answer is {random_number} \n Good Bye!!!")
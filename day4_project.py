import random

print(" Welcome to the Rock, papper and scissors")
user_choice = int(input("What you you choose ?  Type 0 for Rock, 1 for Paper, 2 for Scissors \n"))
computer_choice = random.randint(0,2)
print(f"You chose {user_choice}")
print(f"Computer chose {computer_choice}")

if user_choice >=3 or user_choice < 0:
    print("You entered wrong no, so Computer wins!")
elif user_choice == computer_choice:
    print("Match drawn!")
elif user_choice == 0 and computer_choice == 2:
    print("You win!")
elif user_choice > computer_choice:
    print("You win!")
elif computer_choice > user_choice:
    print("You lose!")
elif user_choice == 2 and computer_choice == 0:
    print("You lose!")

import random

user_choice = int(input("what do you choose ? Type 0 for rock , type 1 for Paper ,type 2 for scissors"))

computer_choice = random.randint(0,2)
print(f"computer choice {computer_choice}")

if user_choice >= 3 or user_choice < 0 :
    print("You type invalid number , You loss !")
elif user_choice == 0 and computer_choice == 2:
    print("You win !")
elif computer_choice ==0 and user_choice == 2:
    print("you loss!")
elif  computer_choice > user_choice :
    print("you loss")
elif user_choice > computer_choice:
    print("you win")
elif user_choice == computer_choice:
    print("its a draw")



import random
option = ("Rock","Paper","Scissor")
user_choice = input("Enter you move = Rock,Paper,Scissor= ").lower()
com_choice = random.choice(option)

if user_choice == "r":
    user_choice = "Rock"
elif user_choice == "p":
    user_choice = "Paper"
elif user_choice == "s":
    user_choice = "Scissor"
else:
    if user_choice == "rock":
        user_choice = "Rock"
    elif user_choice == "paper":
        user_choice = "Paper"
    elif user_choice == "scissor":
        user_choice = "Scissor"

print(f"User choice = {user_choice},computer choice = {com_choice}")

if user_choice not in option:
    print("Invalid Choice by User")
    exit()

if user_choice == com_choice:
    print("MATCH TIE")

elif user_choice == "Rock":
    if com_choice == "Paper":
        print("Paper covers Rock = Computer Wins")
    else:   # Scissors
        print("Rock smashes Scissors = You Win")

elif user_choice == "Paper":
    if com_choice == "Scissor":
        print("Scissor cuts Paper = Computer Wins")
    else:   # Rock
        print("Paper covers Rock = You Win")

elif user_choice == "Scissor":
    if com_choice == "Rock":
        print("Rock smashes Scissor = Computer Wins")
    else:   # Paper
        print("Scissor cuts Paper = You Win")

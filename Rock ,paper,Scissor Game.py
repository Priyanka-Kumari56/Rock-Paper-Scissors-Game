"""
WORKFLOW OF PROJECT:
1- Input from user (Rock, paper, scissor)
2- Computer choice (Computer will choose randomly not conditionally)
3- Result print

cases:
A- Rock
Rock - Rock = tie
Rock - paper = Paper win
Rock - scissor = Rock win

B- Paper 
Paper - Rock = tie
Paper - Rock = Paper win 
Paper - scissor = scissor win 

C- Scissor
Scissor - Scissor = tie
Scissor - Rock = Rock win
Scissor - Paper = Scissor win

"""

"""
WORKFLOW OF PROJECT:

1- Input from user (Rock, Paper, Scissors)
2- Computer choice (Computer will choose randomly)
3- Result print
"""

import random

# List of items
item_list = ["Rock", "Paper", "Scissors"]

# User input
user_choice = input("Enter your move (Rock, Paper, Scissors): ").capitalize()

# Computer choice
comp_choice = random.choice(item_list)

# Print choices
print(f"\nUser choice = {user_choice}")
print(f"Computer choice = {comp_choice}\n")

# Winner logic
if user_choice == comp_choice:
    print("Result = It's a TIE")

elif user_choice == "Rock":
    if comp_choice == "Scissors":
        print("Result = You WIN")
    else:
        print("Result = Computer WINS ")

elif user_choice == "Paper":
    if comp_choice == "Rock":
        print("Result = You WIN ")
    else:
        print("Result = Computer WINS ")

elif user_choice == "Scissors":
    if comp_choice == "Paper":
        print("Result = You WIN ")
    else:
        print("Result = Computer WINS ")

else:
    print("Invalid Input ❌ Please run again.")
    

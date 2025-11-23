'''
WORKFLOW of project
--------------------
1-->input from user(rock,paper,scissor)
2-->random computer choice
3-->print result

CONDITIONS and CASES
---------------------
1-->ROCK
rock--rock: tie
rock--paper: paper
rock--scissor: rock

2-->PAPER
paper--paper: tie
paper--scissor: scissor
paper--rock: paper

3-->SCISSOR
scissor--scissor: tie
scissor--rock: rock
scissor--paper: scissor

'''
import random
my_list=["rock","paper","scissor"]

user_choice=input("Enter your move (rock,paper,scissor):  ").lower()
computer_choice=random.choice(my_list)

print(f"user choice = {user_choice} and computer choice = {computer_choice}")

if user_choice==computer_choice:
    print("Match  tie")

elif user_choice=="rock":
    if computer_choice=="paper":
        print("computer win")
    else:
        print("you win")
        
elif user_choice=="paper":
    if computer_choice=="scissor":
        print("computer win")
    else:
        print("you win")
        
elif user_choice=="scissor":
    if computer_choice=="rock":
        print("computer win")
    else:
        print("you win")   

else:
    print("invalid input")                                     



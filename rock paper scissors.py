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

user_choice=int(input("Enter your move (rock,paper,scissor):  "))
computer_choice=random.choice(my_list)

print(f"user choice = {user_choice} and computer choice = {computer_choice}")



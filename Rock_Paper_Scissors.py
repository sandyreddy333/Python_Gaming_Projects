
import random
options=["rock", "paper", "scissors"]
while True:
    computer_score=0
    user_score=0
    user_input=input("Select rock/paper/scissors or q for quit").lower()
    if user_input=="q":
        break
    if user_input not in options:
        continue
    else:
        r=random.randint(0,2)
        computer_input=options[r]
        if user_input=="rock" and computer_input=="scissors":
            print("you won!")
            user_score+=1
        elif user_input=="paper" and computer_input=="rock":
            print("you won!")
            user_score+=1
        elif user_input=="scissors" and computer_input=="paper":
            print("you won!")
            user_score+=1
        else:
            computer_score+=1
            print("computer won!")

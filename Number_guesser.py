import random

top_range= input("Enter a number: ")
if top_range.isdigit():
    top_range=int(top_range)
    if top_range<=0:
        print("please type a number greater than zero next time!")
        quit()
else:
    print("please enter a number next time")
    quit()
random_num=random.randint(0,top_range)
guesses=0
while True:
    user_guess=input("Guess the number: ")
    guesses+=1
    if user_guess.isdigit():
        user_guess=int(user_guess)
    else:
        print("Enter a number a next time")
        continue
    if random_num==user_guess:
        print("Yay! you are correct")
        break
    elif random_num<user_guess:
        print("Too high! Try again")
    else:
        print("Too low! Trya again")
print("you made it in ", guesses, " guesses")

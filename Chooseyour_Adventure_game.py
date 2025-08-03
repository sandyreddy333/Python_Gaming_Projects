
name=input("Type your name: ")
print("Welcome ",name, "to thus adventure!")
m=input("You are on a dusty path and came to end,you can go to left/right or q for quit()?").lower()
if m=="left":
    m==input("you came to a ocean, do you want to swim or walk around").lower()
    if m=="ocean":
        print("you swam across and eaten by a crocodile")
    elif m=="walk":
        print("you walked around, ran out of water and you lost the game")
    else:
        print("Not a valid choice, you lost!")
elif m=="right":
    m=input("you came to a palace, do you want to visit palace or walk away, say yes or no: ").lower()
    if m=="yes":
        m==input("You found a haunting room, do you want to go inside ? yes/no: ").lower()
        if m=="yes":
            print("Hurray! you found treasure")
        elif m=="no":
            print("you are eaten by a monster")
        else:
            print("Not a valid choice, you lost!")
    elif m=="no":
        print("you lost the chance to get treasure")
    else:
        print("Not a valid choice, you lost!")
else:
    print("Not a valid choice, you lost!")

                  








































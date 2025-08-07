import random
def roll():
    r=random.randint(1,6)
    return r 

winning_score=50
players=input("Enter the no.of players(2-4): ")
if players.isdigit():
    players=int(players)
    if players < 2 or players > 4:
        print("Invalid number of players. Game requires between 2 and 4 players")
        quit()
else:
    print("Invalid input")
    quit()
score=0
players_lis=[0 for _ in range(players)]
while (max(players_lis))<winning_score:
    print(players_lis)
    for i in range(players):
        y=input("do you want to play (y or n)?: ").lower()
        if y == 'y':
            r = roll()
            if r==1:
                players_lis[i]=0
                print("you rolled 1, so your score became zero. Good luck in your next turn!")
                continue
            players_lis[i] += r
        elif y == 'n':
            continue  
        else:
            print('Enter valid input!')
            continue

k=players_lis.index(max(players_lis))
print("player",k+1 , "won the game!")



print('Hello, Welcome to the computer quiz!')
k=input('Do you want to play the game ').lower()
score=0
if k!='yes':
    quit()
m=input("What's the full form of ROM?").lower()
if m=='read only memory':
    print('yay! you are right')
    score+=1
else:
    print('oops! better luck for the next question ')
m=input("What's the full form of ATM?").lower()
if m=='automated teller machine':
    print('yay! you are right')
    score+=1
else:
    print('oops! better luck next time ')
print('you got '+str(score)+' points')
print('you got ' +str((score/2)*100) + '%')

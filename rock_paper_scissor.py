import random

#why is the computer winning all the time? 

user_wins = 0
computer_wins = 0

options = ['rock' , 'paper' , 'scissors']
options[0]

while True:
    user_input = input('type rock/paper/scissors or q to quit: ').lower()
    if user_input == 'q':
        break

    if user_input not in options:
        continue
    
    random_number = random.randint(0, 2)

    computer_pick = options[random_number]
    print('computer picked', computer_pick , '.')

    if computer_pick == 'rock' and computer_pick == 'scissors':
        print('you won!')
        user_wins += 1
        continue

    if computer_pick == 'scissors' and computer_pick == 'paper':
        print('you won!')
        user_wins += 1
        continue

    if computer_pick == 'paper' and computer_pick == 'rock':
        print('you won!')
        user_wins += 1
        continue

    elif user_input == computer_pick:
        print('you and the computer tied. ')
 

    else:
        print('computer won!')
        computer_wins += 1


print('you won', user_wins,'times.')
print('computer won', computer_wins, 'times.')

print('goodbye!')
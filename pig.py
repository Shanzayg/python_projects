import random

def roll():
    min_value = 1
    max_value = 6
    roll = random.randint(min_value, max_value)
    return roll

value = roll()

while True:
    players = input('enter the no. of players (2-4): ')
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4 : 
          break
        else:
          print('must be bw 2-4 players. ')
    else:
       print('invalid! try again. ')

max_score = 50
player_scores = [0 for _ in range (players)]

while max (player_scores) < max_score:
   should_roll = input('would you like to roll? ')
   if should_roll.lower() != 'y':
      break
   value = roll()
   current_score = 0
   if value == 1:
      current_score = 0
      print('you rolled a one ! your turn is done. ')
   else:
      print('you rolled a: ', value)
      current_score += value


print('your score is: ', current_score)


for players_idx in range (players):
   player_scores[player_scores] += current_score
   print('your total score is:', player_scores [players_idx])
   print('\n player number', players_idx + 1, 'turn has just started!\n')
   print('your total score is: ', player_scores[players_idx], '\n')

max_score = max(player_scores)
winning_idx = player_scores.index(max_score)
print('player_number',winning_idx + 1,'is the winner with a score of: ',max_score)



        



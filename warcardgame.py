import random
import time



cards = ['2', '3', '4', '5', '6', '7', '8', '9', 'X', 'J', 'Q', 'K', 'A']             # '10 written as 'X'
suits = ['C', 'D', 'H', 'S']

deck_of_cards = []; 

def determine_winner(card_p, card_c):
    if card_p!='ZZ' and card_c!='ZZ':
      if cards.index(card_p[1])>cards.index(card_c[1]):
        return 1
      elif cards.index(card_p[1])<cards.index(card_c[1]):
        return 2
      else:
         return 0
    else:
       if card_p=='ZZ' and card_c!='ZZ':
          return 1
       elif card_p!='ZZ' and card_c=='ZZ':
          return 2
       else:
          return 0
       
      


for kk in range(len(suits)):
    for jj in range(len(cards)):
        deck_of_cards.append(suits[kk]+cards[jj])


print('unshuffled deck-')
for kk in range(len(deck_of_cards)):
    print(deck_of_cards[kk], end = ' ')
print()
    
random.shuffle(deck_of_cards) 

print('And the shuffled deck:')
for kk in range(len(deck_of_cards)):
    print(deck_of_cards[kk], end = ' ')

toss = random.choice(deck_of_cards)
print()
if toss[0] == 'C' or toss[0] == 'D':
    first_mover = 'player'
    print('Congratulations! You won the toss, so you play first...')
else:
    first_mover = 'computer'
    print('Computer won the toss, it will play first...')


deck_of_cards.append("ZZ")
deck_of_cards.append("ZZ")
random.shuffle(deck_of_cards)


player_cards = deck_of_cards[0::2]
comput = deck_of_cards[1::2]
table_cards = []

move_complete = False
game_complete = False
moves_played = 0

while not(game_complete):
  
  move_complete = False
  if len(player_cards)<3 or len (comput)<3:
     move_complete = True
     game_complete = True
  
  if len(player_cards)<1 or len(comput)<1:
    move_complete = True
    game_complete = True
  
  while not(move_complete):
    choice_done = False
    while not choice_done:
       print("Select a card from these:", end = '')
       card_p = input(player_cards[0] + ',' + player_cards[1] + ',' + player_cards[2] + '\n')
       if card_p in player_cards[0:3:1]:
          player_cards.remove(card_p)
          choice_done = True

    #card_p = player_cards.pop(0)
    card_c = comput.pop(0)
    print()
    print('your card is:', card_p)
    print("The computer's card is:", card_c)
    

    table_cards.append(card_p)
    table_cards.append(card_c)

    winner = determine_winner(card_p, card_c)
    
    if winner == 1:
      print('You win this round!')
      input()
      player_cards.extend(table_cards)
      table_cards.clear()
      move_complete = True
      moves_played = moves_played + 1
    elif winner == 2:
      print('The computer wins this round! ')
      input()
      comput.extend(table_cards)
      table_cards.clear()
      move_complete = True
      moves_played = moves_played + 1
    else:
      print("ITS WAR!!!")
      input()
      if len(player_cards)<4 or len(comput)<4:
        move_complete = True
      else:
        table_cards.extend(player_cards[0:3])
        table_cards.extend(comput[0:3])            
        del player_cards[0:3]
        del comput[0:3]
    if moves_played == 100:
      game_complete = True
		
    print("Player Cards:", len(player_cards), "Computer Cards:", len(comput), "Table Cards:", len(table_cards))    


print()
print()

if len(player_cards) > len(comput):
	print('the player wins!')
elif len(player_cards) < len(comput):
	print('The computer wins!')
else:
	print("It's a tie!")
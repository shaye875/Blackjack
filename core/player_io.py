from core.game_logic import *

from core.deck import *
def ask_player_action() -> str:
    while True:
       s_or_h = input("please enter S to finish your turn or H to play:")
       if s_or_h == "S" or "H":
           return s_or_h

def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:
    print("we begin to play")
    deal_two_each(deck,player,dealer)
    while True:
     print("now the turn is p-layer")
     ask = ask_player_action()
     if ask == "H":
        player["hand"].append(deck.pop())
        hand = calculate_hand_value(player["hand"])
        print(f"now the player have {hand}")
        if hand > 21:
            print("you lost the game")
            return
        continue
     elif ask == "S":
          deal = dealer_play(deck,dealer)
          if deal == False:
              print("the player is win beacouse delaer hand moro to 21")
              return
          else:
              player = calculate_hand_value(player["hand"])
              dealer = calculate_hand_value(dealer["hand"])
              if player > dealer:
                  print(f"player have {player} dealer have {dealer} player is win")
                  return
              elif dealer > player:
                  print(f"player have {player} dealer have {dealer} dealer is win")
                  return
              else:
                  print(f"player have {player} dealer have {dealer}")
                  return






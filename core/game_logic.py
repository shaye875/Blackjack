def calculate_hand_value(hand: list[dict]) -> int:
    count = 0
    for i in range(len(hand)):
      try:
        count+=int(hand[i]["mark"])
      except:
          if hand[i]["mark"] == "J":
              count+=10
          elif hand[i]["mark"] == "Q":
              count+=10
          elif hand[i]["mark"] == "K":
              count+=10
          elif hand[i]["mark"] == "A":
              count+=1
    return count

def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    for _ in range(2):
      player["hand"].append(deck.pop())

      dealer["hand"].append(deck.pop())

    print("the player have",calculate_hand_value(player["hand"]))
    print("the dealer have", calculate_hand_value(dealer["hand"]))

def dealer_play(deck: list[dict], dealer: dict) -> bool:
    while True:
        sum_hand = calculate_hand_value(dealer["hand"])
        if sum_hand  >= 17 and sum_hand <= 21:
            print("The dealer went over 17 and did not reach 21")
            return True

        dealer["hand"].append(deck.pop())
        sum_hand = calculate_hand_value(dealer["hand"])
        if sum_hand > 21:
            print("There is disqualification")
            return False
        if sum_hand >= 17 and sum_hand <= 21:
            print("The dealer went over 17 and did not reach 21")
            return True


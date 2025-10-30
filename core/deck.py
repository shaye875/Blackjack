import random


def build_standard_deck() -> list[dict]:
    decks = ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
    shapes = ["H","C","D","S"]
    list_of_decs = []
    for i in range(len(decks)):
        for j in range(len(shapes)):
            list_of_decs.append({"mark":decks[i],"suite":shapes[j]})
    return list_of_decs

def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for i in range(5000):
        while True:
            i = random.randint(0,len(deck)-1)
            j = random.randint(0,len(deck)-1)
            if i != j:
                if deck[i]["suite"] == "H" and j % 5 ==  0:
                    deck[i],deck[j] = deck[j],deck[i]
                    break
                elif deck[i]["suite"] == "C" and j % 3 ==  0:
                    deck[i], deck[j] = deck[j], deck[i]
                    break
                elif deck[i]["suite"] == "D" and j % 2 ==  0:
                    deck[i], deck[j] = deck[j], deck[i]
                    break
                elif deck[i]["suite"] == "S" and j % 7 ==  0:
                    deck[i], deck[j] = deck[j], deck[i]
                    break
    return deck



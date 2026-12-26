def main():
    
    difficulty = input("Difficulty or Casual? ")
    players = input("Multiplayer or single player? ")
    
    if difficulty == "Difficult":
        if players == "Multiplayer":
            recommend("Poker")
        elif players == "single player":
            recommend("COC")
        else:
            print("enter a valid number of players")
    elif difficulty == "Casual":
        if players == "Multiplayer":
            recommend("Hearts")
        elif players == "single player":
            recommend("clock")
        else:
            print("enter a valid number of players")
    else:
        print("enter a valid difficulty")
    


def recommend(game):
    print("you might like", game)
    
main()
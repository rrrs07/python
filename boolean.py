def main():
    
    difficulty = input("Difficult or Casual? ")
    
    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("enter a valid difficulty")
        return
    
    players = input("Multiplayer or single player? ")
    
    if not (players == "Multiplayer" or players == "single player"):
            print("enter a valid number of players")
            return
    
    if difficulty == "Difficult" and players == "Multiplayer":
        recommend("Poker")
            
    elif difficulty == "Difficult" and players == "single player":
        recommend("COC")
            
    elif difficulty == "Casual" and players == "Multiplayer":
        recommend("Hearts")
            
    else:
        recommend("clock")
    
    


def recommend(game):
    print("you might like", game)
    
main()
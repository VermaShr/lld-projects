from os import name
from board import DiscColor
from player import Player
from game import Game, GameState
def main():
    player1 = Player("Alex", DiscColor.RED)
    player2 = Player("Bob", DiscColor.BLUE)
    game = Game(player1, player2)
    print("Hello")
    while game.get_game_state()==GameState.IN_PROGRESS:
        current = game.get_current_pLayer()
        column = int(input(f"Enter move for player - {current.name}: "))
        if not game.make_move(current, column):
            break
    if game.get_game_state()==GameState.WON:
        print(f"{game.get_winner().name} won")
    elif game.get_game_state()==GameState.DRAW:
        print("Nobody WON")
    else:
        print("Some validation error")


if __name__=="__main__":
    main()
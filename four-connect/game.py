from enum import Enum
from typing import List, Optional
from board import Board
from player import Player
from Move import Move

class GameState(Enum):
    IN_PROGRESS="IN_PROGRESS"
    WON="WON"
    DRAW="DRAW"

class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.player1 = player1
        self.player2 = player2
        self.current_player = player1
        self.state = GameState.IN_PROGRESS
        self.winner:Optional[Player] = None
        self.move_history:List[Move] = []
    
    def make_move(self,player, column):
        if self.state is not GameState.IN_PROGRESS:
            return False
        if player is not self.current_player:
            return False
        row = self.board.place_disc(column, player.color)
        if row==-1:
            return False
        self.move_history.append(Move(player, row, column))
        if self.board.check_win(row,column,player.color):
            self.state=GameState.WON
            self.winner=player
        elif self.board.is_full():
            self.state = GameState.DRAW
        else:
            self.current_player = self.player2 if self.current_player is self.player1 else self.player1
        return True

    def get_current_pLayer(self)->Player:
        return self.current_player

    def get_game_state(self)->GameState:
        return self.state

    def get_winner(self)->Optional[Player]:
        return self.winner
    
    def get_board(self)->Board:
        return self.board
    
    def undo_last_move(self):
        if len(self.move_history)==0:
            return False
        last = self.move_history.pop()
        self.board.clear_cell(last.row, last.column)
        self.current_player = last.player
        self.state = GameState.IN_PROGRESS
        self.winner = None
        return True
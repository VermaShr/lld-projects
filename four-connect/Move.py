from player import Player
class Move:
    def __init__(self, player:Player, row: int, column:int):
        self.player=player
        self.row=row
        self.column=column

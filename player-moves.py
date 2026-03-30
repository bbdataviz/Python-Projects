from abc import ABC, abstractmethod
import random

class Player(ABC):
    def __init__(self):
        self.moves = []
        self.position = (0, 0)
        self.path = [self.position]

    def make_move(self):
        move = random.choice(self.moves)
        self.position = (self.position[0] + move[0], self.position[1] + move[1])
        self.path.append(self.position)
        return self.position

    @abstractmethod
    def level_up(self):
        pass

class Pawn(Player):
    def __init__(self):
        super().__init__()
        self.moves = [(0, 1), (0, -1), (-1, 0), (1, 0)]

    def level_up(self):
        diagonals = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
        return self.moves.extend(diagonals)



pawn = Pawn()
pawn.level_up()
print(pawn.position)
for move in range(10):
    pawn.make_move()
    print(pawn.position)

print(f'MOVES: {pawn.moves}')

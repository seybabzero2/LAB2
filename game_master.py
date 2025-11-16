from game_map import Map
from game_logger import GameLogger

PLAYER_A = 'A'
PLAYER_B = 'B'

PLAYER_MARKER_A = "X"
PLAYER_MARKER_B = "Y"

class MasterClass:
    def __init__(self, winner=0, move=0):
        self.winner = winner
        self.move = move
        self.map = Map(10, 2, 2)
        self.logger = GameLogger()

    def place_ship(self, player, x, y, length, horizontal):
        return self.map.place_ship(player, x, y, length, horizontal)

    def fire(self, attacker, x, y):
        target_map = self.map.mapB if attacker == PLAYER_A else self.map.mapA
        target_symbol = PLAYER_B if attacker == PLAYER_A else PLAYER_A
        hit_marker = PLAYER_MARKER_A if attacker == PLAYER_B else PLAYER_MARKER_B

        if target_map[y][x] == target_symbol:
            target_map[y][x] = hit_marker
            self.logger.log_shot(attacker, x, y, True)

            if attacker == PLAYER_A:
                self.map.counterOfShipsB -= 1
            else:
                self.map.counterOfShipsA -= 1
        else:
            self.logger.log_shot(attacker, x, y, False)

    def fight(self, attacker, x, y):
        self.fire(attacker, x, y)
        winner = self.map.winners()
        if winner:
            self.winner = winner

    def print_maps_by_moves(self, player):
        self.map.print_maps(player)
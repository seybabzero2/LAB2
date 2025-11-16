class Map:
    def __init__(self, size, counterOfShipsA, counterOfShipsB):
        self.size = size

        self.mapA = [['.' for _ in range(size)] for _ in range(size)]
        self.mapB = [['.' for _ in range(size)] for _ in range(size)]

        self.counterOfShipsA = counterOfShipsA
        self.counterOfShipsB = counterOfShipsB

    def place_ship(self, player, x, y, length, horizontal):
        board = self.mapA if player == 'A' else self.mapB
        symbol = player

        if horizontal:
            if x + length > self.size:
                return False
            for i in range(length):
                if board[y][x + i] != '.':
                    return False
            for i in range(length):
                board[y][x + i] = symbol
        else:
            if y + length > self.size:
                return False
            for i in range(length):
                if board[y + i][x] != '.':
                    return False
            for i in range(length):
                board[y + i][x] = symbol

        return True

    def winners(self):
        if self.counterOfShipsA == 0:
            return 'B'
        if self.counterOfShipsB == 0:
            return 'A'
        return 0

    def print_maps(self, player):
        print("\nYOUR MAP")
        if player == 'A':
            board_self = self.mapA
            board_enemy = self.mapB
        else:
            board_self = self.mapB
            board_enemy = self.mapA

        for row in board_self:
            print(" ".join(row))

        print("\nENEMY MAP")
        for row in board_enemy:
            masked = []
            for cell in row:
                if cell in ('X', 'Y', 'o'):
                    masked.append(cell)
                else:
                    masked.append('.')
            print(" ".join(masked))
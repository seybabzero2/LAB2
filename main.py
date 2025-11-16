from game_master import MasterClass
import os

def ask_ship(game, player):
    print(f"\n Гравець {player}: постав корабель (довжина 2)")

    while True:
        try:
            s = input("Введи x y горизонтально(1)/вертикально(0): ").strip()
            x, y, h = map(int, s.split())
            horizontal = True if h == 1 else False

            if game.place_ship(player, x, y, 2, horizontal):
                print("Корабель поставлено!")
                return
            else:
                print("Неможливо поставити корабель. Спробуй інші координати.")
        except:
            print("Невірний ввід. Формат: x y h")


def main():
    game = MasterClass()

    print("Розставлення кораблів")

    ask_ship(game, "A")
    ask_ship(game, "A")

    ask_ship(game, "B")
    ask_ship(game, "B")

    print("\nПочаток гри")

    attacker = "A"

    while not game.winner:
        try:
            s = input(f"player {attacker} move (x y): ").strip()
            x_move, y_move = list(map(int, s.split()))
            if not (0 <= x_move <= 9 and 0 <= y_move <= 9):
                print("Координати мають бути в межах 0 та 9")
                continue
        except:
            print("Помилка")
            continue

        os.system('clear') # change if u in Windows (or delete)

        game.fight(attacker, x_move, y_move)

        game.print_maps_by_moves(attacker)
        print("\n-------------------------------\n")

        if game.winner:
            print(f"player {game.winner} wins!")
            break

        attacker = "B" if attacker == "A" else "A"


if __name__ == "__main__":
    main()

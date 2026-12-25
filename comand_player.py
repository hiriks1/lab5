def ships():
    c = "12345"
    print("Расставьте свои корабли:")

    placed = set()
    while len(placed) != 5:
        coord = input(
            f"Введите координаты {len(placed) + 1} корабля (формат Y X; если хотите выйти, то напишите 0) "
        ).replace(" ", "")

        if coord == "0":
            return []
        elif len(coord) == 2 and coord[0] in c and coord[1] in c:
            cell = (int(coord[0]) - 1) * 5 + (int(coord[1]) - 1)
            if cell in placed:
                print("--Здесь уже стоит корабль--")
            else:
                placed.add(cell)
        else:
            print("--Некорректный ввод--")
    return list(placed)


def fire(data):
    c = "12345"

    while True:
        coord = input(
            "Введите координаты клетки, по которой хотите выстрелить (формат Y X; 0 - выход из игры): "
        ).replace(" ", "")

        if len(coord) == 2 and coord[0] in c and coord[1] in c:
            board_coord = (int(coord[0]) - 1) * 5 + (int(coord[1]) - 1)

            if board_coord not in data["player_move"]:
                if board_coord in data["ships_bot"]:
                    data["board_bot"][board_coord] = "X"
                    data["player_stats"][0] += 1
                    data["player_move"].append(board_coord)
                    print("--ВЫ ПОПАЛИ--")
                    return 1
                else:
                    data["board_bot"][board_coord] = "O"
                    data["player_stats"][1] += 1
                    data["player_move"].append(board_coord)
                    print("--ВЫ ПРОМАЗАЛИ--")
                    return 1
            else:
                print("--ВЫ УЖЕ СТРЕЛЯЛИ ПО ЭТОМУ ПОЛЮ--")
        elif coord == "0":
            return 0
        else:
            print("--Некорректный ввод--")


def board(data):
    return ["  1 2 3 4 5"] + [
        f"{i + 1} " + " ".join(data["board_player"][i * 5 : (i + 1) * 5])
        for i in range(5)
    ]


def show_help():
    print(
        "Огонь - 1; Возможные ходы - 2\n"
        "Доска бота - 3; Ваша доска - 4\n"
        "Статистика партии - 5; Оставшиеся в живых ваши корабли - 6; Ваши подбитые корабли - 7\n"
        "Сохранить игру - 8 / save; Загрузить игру - load\n"
        "Выйти из игры - 0"
    )

import json
import pathlib
import random
import comand_bot
import comand_player
import save


def get_available_moves(data):
    return [i for i in range(25) if i not in data["player_move"]]


def get_alive_ships(data):
    return [i for i in data["ships_player"] if i not in data["bot_move"]]


def get_sunk_ships(data):
    checked = [i if i in data["bot_move"] else None for i in data["ships_player"]]
    return [i for i in checked if i is not None]


def start(folder_name, file_name):
    def new_start():
        while True:
            do = input("Начать игру (да - 1; нет - 0)?\n").replace(" ", "")

            match do:
                case "1":
                    ships_player = comand_player.ships()
                    if not ships_player:
                        print("Досвидания!")
                        return 0, {}

                    data = {
                        "board_bot": ["~" for _ in range(25)],
                        "board_player": [
                            "S" if i in ships_player else "~" for i in range(25)
                        ],
                        "ships_bot": comand_bot.ships(),
                        "ships_player": ships_player,
                        "bot_will_move": [i for i in range(25)],
                        "bot_move": [],
                        "player_move": [],
                        "bot_stats": [0, 0],
                        "player_stats": [0, 0],
                        "move": random.randint(0, 1),
                    }
                    return 1, data
                case "0":
                    print("Досвидания!")
                    return 0, {}
                case _:
                    print("--Некорректный ввод--")

    if not (pathlib.Path(folder_name) / file_name).is_file():
        return new_start()

    while True:
        do = input("Вы хотите загрузить прошлую партию (да - 1; нет - 0)?\n").strip()
        match do:
            case "1":
                try:
                    data = save.load(folder_name, file_name)
                    print("Данные загружены!")
                    return 1, data
                except FileNotFoundError:
                    print(f"--Файла с названием {file_name} не найдено--")
                    return 0, {}
                except json.JSONDecodeError:
                    print("--Файл сохранения повреждён--")
                    return 0, {}
            case "0":
                return new_start()
            case _:
                print("--Некорректный ввод--")


def game(folder_name, file_name, data):
    while True:
        if data["player_stats"][0] == 5:
            print("Вы победили!")
            return
        if data["bot_stats"][0] == 5:
            print("Вы проиграли!")
            return

        if not data["move"]:
            print("Ход бота!")

            comand_bot.move(data)
            data["move"] = 1
        else:
            print("Ваш ход!")

            while data["move"]:
                do = input("Что вы хотите сделать (9 - список команд)?\n").strip().lower()

                match do:
                    case "9":
                        comand_player.show_help()
                    case "0":
                        print("Досвидания!")
                        return
                    case "1":
                        res = comand_player.fire(data)
                        if not res:
                            print("Досвидания!")
                            return
                        data["move"] = 0
                    case "2":
                        can_move = get_available_moves(data)
                        if not can_move:
                            print("--Нет доступных ходов--")
                        else:
                            print("--Список возможных ходов--\nY X")
                            for i in can_move:
                                print(i // 5 + 1, i % 5 + 1)
                    case "3":
                        print("\n".join(comand_bot.board(data)))
                    case "4":
                        print("\n".join(comand_player.board(data)))
                    case "5":
                        print(
                            f"Бот подбил - {data['bot_stats'][0]}, промазал - {data['bot_stats'][1]}"
                        )
                        print(
                            f"Вы подбили - {data['player_stats'][0]}, промазали - {data['player_stats'][1]}"
                        )
                    case "6":
                        life = get_alive_ships(data)
                        if not life:
                            print("--У вас не осталось живых кораблей--")
                        else:
                            print("--У вас остались следующие корабли--\nY X")
                            for i in life:
                                print(i // 5 + 1, i % 5 + 1)
                    case "7":
                        die = get_sunk_ships(data)
                        if not die:
                            print("--У вас пока нет потопленных кораблей--")
                        else:
                            print("--У вас потопили следующие корабли--\nY X")
                            for i in die:
                                print(i // 5 + 1, i % 5 + 1)
                    case "8" | "save":
                        try:
                            save.save(data, folder_name, file_name)
                            save_path = pathlib.Path(folder_name) / file_name
                            print(f"--Партия сохранена в {save_path}--")
                        except OSError:
                            print("--Неверный путь для сохранения игры--")
                    case "load":
                        try:
                            data = save.load(folder_name, file_name)
                            print("--Данные загружены!--")
                            if data["player_stats"][0] == 5 or data["bot_stats"][0] == 5:
                                break
                        except FileNotFoundError:
                            print(f"--Файла с названием {file_name} не найдено--")
                        except json.JSONDecodeError:
                            print("--Файл сохранения повреждён--")
                        except OSError:
                            print("--Ошибка при загрузке игры--")
                    case _:
                        print("--Некорректный ввод--")

import random


def ships():
    return random.sample(range(0, 25), 5)


def board(data):
    return ["  1 2 3 4 5"] + [
        f"{i + 1} " + " ".join(data["board_bot"][i * 5 : (i + 1) * 5])
        for i in range(5)
    ]


def move(data):
    if not data["bot_will_move"]:
        return

    move_coord = data["bot_will_move"].pop(
        random.randint(0, len(data["bot_will_move"]) - 1)
    )

    data["bot_move"].append(move_coord)
    if move_coord in data["ships_player"]:
        data["bot_stats"][0] += 1
        data["board_player"][move_coord] = "X"
        print("--БОТ ПОПАЛ--")
    else:
        data["bot_stats"][1] += 1
        data["board_player"][move_coord] = "O"
        print("--БОТ ПРОМАЗАЛ--")

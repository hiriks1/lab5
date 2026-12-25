import json
import pytest
import save


TEST_DATA = [
    {
        "board_bot": [
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "~",
        ],
        "board_player": [
            "S", "~", "~", "~", "~",
            "~", "S", "~", "~", "~",
            "~", "~", "S", "~", "~",
            "~", "O", "~", "S", "~",
            "~", "~", "~", "~", "S",
        ],
        "ships_bot": [19, 10, 14, 12, 5],
        "ships_player": [0, 6, 12, 18, 24],
        "bot_will_move": [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
            12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24,
        ],
        "bot_move": [16],
        "player_move": [],
        "bot_stats": [0, 1],
        "player_stats": [0, 0],
        "move": 1,
    },
    {
        "board_bot": [
            "X", "~", "~", "~", "~",
            "~", "O", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "O", "~",
            "~", "~", "~", "~", "X",
        ],
        "board_player": [
            "S", "~", "~", "~", "~",
            "~", "S", "~", "~", "~",
            "~", "~", "S", "~", "~",
            "~", "O", "S", "O", "S",
            "~", "O", "O", "~", "~",
        ],
        "ships_bot": [14, 12, 4, 24, 0],
        "ships_player": [0, 6, 12, 17, 19],
        "bot_will_move": [
            0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
            11, 12, 13, 14, 15, 17, 19, 20, 23, 24,
        ],
        "bot_move": [18, 22, 21, 16],
        "player_move": [0, 6, 18, 24],
        "bot_stats": [0, 4],
        "player_stats": [2, 2],
        "move": 1,
    },
    {
        "board_bot": [
            "X", "O", "O", "O", "X",
            "O", "O", "O", "O", "O",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "O", "~",
            "~", "~", "~", "~", "X",
        ],
        "board_player": [
            "X", "~", "~", "O", "~",
            "~", "S", "~", "~", "~",
            "O", "~", "S", "~", "~",
            "O", "O", "X", "O", "X",
            "O", "O", "O", "O", "~",
        ],
        "ships_bot": [14, 12, 4, 24, 0],
        "ships_player": [0, 6, 12, 17, 19],
        "bot_will_move": [1, 2, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 24],
        "bot_move": [18, 22, 21, 16, 0, 15, 17, 19, 10, 20, 3, 23],
        "player_move": [0, 6, 18, 24, 1, 2, 3, 4, 5, 7, 8, 9],
        "bot_stats": [3, 9],
        "player_stats": [3, 9],
        "move": 1,
    },
    {
        "board_bot": [
            "X", "O", "O", "O", "X",
            "O", "O", "O", "O", "O",
            "~", "~", "X", "~", "X",
            "~", "~", "~", "O", "~",
            "~", "~", "~", "~", "X",
        ],
        "board_player": [
            "X", "~", "~", "O", "~",
            "~", "X", "~", "~", "~",
            "O", "~", "X", "~", "~",
            "O", "O", "X", "O", "X",
            "O", "O", "O", "O", "~",
        ],
        "ships_bot": [14, 12, 4, 24, 0],
        "ships_player": [0, 6, 12, 17, 19],
        "bot_will_move": [1, 2, 4, 5, 7, 8, 9, 11, 13, 14, 24],
        "bot_move": [18, 22, 21, 16, 0, 15, 17, 19, 10, 20, 3, 23, 6, 12],
        "player_move": [0, 6, 18, 24, 1, 2, 3, 4, 5, 7, 8, 9, 12, 14],
        "bot_stats": [5, 9],
        "player_stats": [5, 9],
        "move": 0,
    },
]


@pytest.mark.parametrize("data", TEST_DATA)
def test_save_and_load(tmp_path, data):
    save.save(data, tmp_path, "seabattle_save.json")
    assert (tmp_path / "seabattle_save.json").is_file()

    loaded = save.load(tmp_path, "seabattle_save.json")
    assert loaded == data


@pytest.mark.parametrize(
    "broken_content",
    [
        "{broken json",
        "",
        '{"board_bot": ["~", "~",',
    ],
)
def test_load_broken_json(tmp_path, broken_content):
    file_path = tmp_path / "seabattle_save.json"
    file_path.write_text(broken_content, encoding="utf-8")

    with pytest.raises(json.JSONDecodeError):
        save.load(tmp_path, "seabattle_save.json")


def test_load_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        save.load(tmp_path, "seabattle_save.json")

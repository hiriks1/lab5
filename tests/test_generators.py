import pytest
import comand_bot
import comand_player
import comand_system


ALIVE_SHIPS_CASES = [
    ([0, 6, 12, 18, 24], [], [0, 6, 12, 18, 24]),
    ([0, 6, 12, 18, 24], [1, 2, 3], [0, 6, 12, 18, 24]),
    ([0, 6, 12, 18, 24], [0, 12, 5, 19], [6, 18, 24]),
    ([0, 6, 12, 18, 24], [0, 6, 12, 18, 24, 1], []),
]

SUNK_SHIPS_CASES = [
    ([0, 6, 12, 18, 24], [], []),
    ([0, 6, 12, 18, 24], [1, 2, 3], []),
    ([0, 6, 12, 18, 24], [0, 12, 5, 19], [0, 12]),
    ([0, 6, 12, 18, 24], [0, 6, 12, 18, 24, 1], [0, 6, 12, 18, 24]),
]

AVAILABLE_MOVES_CASES = [
    ([], list(range(25))),
    (
        [0, 6, 18, 24],
        [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23],
    ),
    (list(range(24)), [24]),
    (list(range(25)), []),
]


@pytest.mark.parametrize("ships_player, bot_move, expected", ALIVE_SHIPS_CASES)
def test_alive_ships(ships_player, bot_move, expected):
    data = {"ships_player": ships_player, "bot_move": bot_move}
    assert comand_system.get_alive_ships(data) == expected


@pytest.mark.parametrize("ships_player, bot_move, expected", SUNK_SHIPS_CASES)
def test_sunk_ships(ships_player, bot_move, expected):
    data = {"ships_player": ships_player, "bot_move": bot_move}
    assert comand_system.get_sunk_ships(data) == expected


@pytest.mark.parametrize("player_move, expected", AVAILABLE_MOVES_CASES)
def test_available_moves(player_move, expected):
    data = {"player_move": player_move}
    result = comand_system.get_available_moves(data)

    assert result == expected
    for cell in player_move:
        assert cell not in result


@pytest.fixture
def sample_boards():
    return {
        "board_player": [
            "S", "~", "~", "~", "~",
            "~", "X", "~", "~", "~",
            "~", "~", "O", "~", "~",
            "~", "~", "~", "S", "~",
            "~", "~", "~", "~", "S",
        ],
        "board_bot": [
            "X", "~", "~", "~", "~",
            "~", "O", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "~",
            "~", "~", "~", "~", "X",
        ],
    }


def test_player_board_lines(sample_boards):
    expected = [
        "  1 2 3 4 5",
        "1 S ~ ~ ~ ~",
        "2 ~ X ~ ~ ~",
        "3 ~ ~ O ~ ~",
        "4 ~ ~ ~ S ~",
        "5 ~ ~ ~ ~ S",
    ]
    assert comand_player.board(sample_boards) == expected


def test_bot_board_lines(sample_boards):
    expected = [
        "  1 2 3 4 5",
        "1 X ~ ~ ~ ~",
        "2 ~ O ~ ~ ~",
        "3 ~ ~ ~ ~ ~",
        "4 ~ ~ ~ ~ ~",
        "5 ~ ~ ~ ~ X",
    ]
    assert comand_bot.board(sample_boards) == expected

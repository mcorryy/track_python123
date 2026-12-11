import pytest

from src.bowling_game import BowlingGame

pytestmark = pytest.mark.unit


@pytest.fixture
def game() -> BowlingGame:
    return BowlingGame()


def roll_many(game: BowlingGame, n: int, pins: int) -> None:
    for _ in range(n):
        game.roll(pins)


def test_should_score_gutter_game(game: BowlingGame) -> None:
    roll_many(game, 20, 0)
    assert game.score() == 0


def test_should_score_all_ones(game: BowlingGame) -> None:
    roll_many(game, 20, 1)
    assert game.score() == 20


def test_should_score_one_spare(game: BowlingGame) -> None:
    game.roll(5)
    game.roll(5)  # Spare
    game.roll(3)
    roll_many(game, 17, 0)
    assert game.score() == 16


def test_should_score_one_strike(game: BowlingGame) -> None:
    game.roll(10)  # Strike
    game.roll(3)
    game.roll(4)
    roll_many(game, 16, 0)
    assert game.score() == 24


def test_should_score_perfect_game(game: BowlingGame) -> None:
    roll_many(game, 12, 10)
    assert game.score() == 300

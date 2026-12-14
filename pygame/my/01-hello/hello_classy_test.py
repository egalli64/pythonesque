"""
My PyGame CE tutorial: https://github.com/egalli64/pythonesque/ pygame/my folder

Tester for hello_classy Game
"""
from unittest.mock import MagicMock, patch

import pytest
import pygame

from hello_classy import Game


@pytest.fixture
def window() -> MagicMock:
    return MagicMock()


@pytest.fixture
def game(window: MagicMock) -> Game:
    return Game(window)


def test_new_game_is_running(game: Game) -> None:
    assert game.running is True


def test_draw_flips_window(game: Game, window: MagicMock) -> None:
    game.draw()
    window.flip.assert_called_once()


def test_quit_stops_the_game(game: Game) -> None:
    event = pygame.event.Event(pygame.QUIT)
    with patch("pygame.event.get", return_value=[event]):
        game.handle_events()

    assert game.running is False


def test_escape_stops_the_game(game: Game) -> None:
    event = pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)
    with patch("pygame.event.get", return_value=[event]):
        game.handle_events()

    assert game.running is False

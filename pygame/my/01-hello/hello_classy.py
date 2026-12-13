"""
My PyGame CE tutorial: https://github.com/egalli64/pythonesque/ pygame/my folder

An Object-Oriented Hello PyGame app
"""
from pathlib import Path
import logging.config

import pygame

TITLE = "Hello, pygame-ce (w/class)!"
WIN_SIZE = (500, 300)
FPS = 30
BACKGROUND_COLOR = "darkgray"

LOG_CONF = Path(__file__).resolve().parents[1] / "logging.conf"
log = logging.getLogger(__name__)


class Game:
    def __init__(self, window: pygame.Window) -> None:
        log.info("Window size is %s", window.size)

        self.window = window
        self.screen = window.get_surface()
        self.running = True

    def run(self) -> None:
        clock = pygame.time.Clock()

        while self.running:
            clock.tick(FPS)

            self.handle_events()
            self.draw()

    def handle_events(self) -> None:
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    log.info("Quit the window")
                    self.running = False
                case pygame.KEYDOWN if event.key == pygame.K_ESCAPE:
                    log.info("Quit by escape")
                    self.running = False

    def draw(self) -> None:
        self.screen.fill(BACKGROUND_COLOR)
        self.window.flip()


if __name__ == "__main__":
    logging.config.fileConfig(LOG_CONF, disable_existing_loggers=False)

    pygame.init()
    # Decoupling the Game object from the actual window provider (to allow mock testing)
    main_window = pygame.Window(TITLE, WIN_SIZE)

    try:
        Game(main_window).run()
    finally:
        pygame.quit()

"""
My PyGame CE tutorial: https://github.com/egalli64/pythonesque/ pygame/my folder

A Hello PyGame app
"""
from pathlib import Path
import logging.config

import pygame

TITLE = "Hello, pygame-ce!"
WIN_SIZE = (500, 300)
WIN_POS = (50, 50)
FPS = 30  # For such a simple app, 30 frames per second is more than enough
BACKGROUND_COLOR = "darkgray"

LOG_CONF = Path(__file__).resolve().parents[1] / "logging.conf"
log = logging.getLogger(__name__)


def main() -> None:
    window = pygame.Window(TITLE, WIN_SIZE, WIN_POS)
    log.info("Window size %s", window.size)

    screen = window.get_surface()
    clock = pygame.time.Clock()

    running = True
    while running:
        clock.tick(FPS)

        # 1. Input
        for event in pygame.event.get():
            match event.type:
                case pygame.QUIT:
                    log.info("Quit the window")
                    running = False
                case pygame.KEYDOWN if event.key == pygame.K_ESCAPE:
                    log.info("Quit by escape")
                    running = False

        # 2. Update (currently empty)

        # 3. Draw
        screen.fill(BACKGROUND_COLOR)
        window.flip()


if __name__ == "__main__":
    logging.config.fileConfig(LOG_CONF, disable_existing_loggers=False)

    pygame.init()

    try:
        main()
    finally:
        pygame.quit()

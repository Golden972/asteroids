import pygame

from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from logger import log_state


def main():
    _ = pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0.0

    while True:
        dt = game_clock.tick(60) / 1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        _ = screen.fill("black")
        pygame.display.flip()



if __name__ == "__main__":
    main()

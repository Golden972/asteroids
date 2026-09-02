import pygame

from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from logger import log_state
from player import Player


def main():
    _ = pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0.0
    start_x = SCREEN_WIDTH / 2
    start_y = SCREEN_HEIGHT /2
    player = Player(start_x, start_y)

    # Game loop
    while True:
        dt = game_clock.tick(60) / 1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        player.update(dt)
        _ = screen.fill("black")
        player.draw(screen)
        pygame.display.flip()



if __name__ == "__main__":
    main()

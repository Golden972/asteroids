import pygame

from constants import (
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from logger import log_state
from player import Player


def main():
    _ = pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)

    start_x = SCREEN_WIDTH / 2
    start_y = SCREEN_HEIGHT / 2
    player = Player(start_x, start_y)

    dt = 0.0

    # Game loop
    while True:
        # 60 FPS Lock
        dt = game_clock.tick(60) / 1000

        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        _ = screen.fill("black")

        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()

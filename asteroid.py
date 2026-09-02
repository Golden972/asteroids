import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def split(self) -> None:
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        angle = random.uniform(20, 50)

        new_velocity1 = self.velocity.rotate(angle)
        new_velocity2 = self.velocity.rotate(-angle)

        new_radius = self.radius - ASTEROID_MIN_RADIUS
        x, y = self.position
        new_asteroid1 = Asteroid(x, y, new_radius)
        new_asteroid2 = Asteroid(x, y, new_radius)
        new_asteroid1.velocity = new_velocity1 * 1.2
        new_asteroid2.velocity = new_velocity2 * 1.2

    def draw(self, screen) -> None:
        _ = pygame.draw.circle(
                screen,
                "white",
                self.position,
                self.radius,
                LINE_WIDTH,
        )

    def update(self, dt) -> None:
        self.position += self.velocity * dt

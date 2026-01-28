from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        rand_num = random.uniform(20, 50)
        velocity = self.velocity.rotate(rand_num)
        minus_velocity = self.velocity.rotate(-rand_num)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_one = Asteroid(self.position.x, self.position.y, new_radius)
        child_two = Asteroid(self.position.x, self.position.y, new_radius)
        child_one.velocity = velocity * 1.2
        child_two.velocity = minus_velocity * 1.2

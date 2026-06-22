import pygame
import random
from circleshape import CircleShape
from logger import log_event
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from constants import ASTEROID_MAX_RADIUS

class Asteroid(CircleShape):
    
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        spawn_angle = random.uniform(20, 50)
        angle_one = self.velocity.rotate(spawn_angle)
        angle_two = self.velocity.rotate(-spawn_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        split_one = Asteroid(self.position.x, self.position.y, new_radius)
        split_one.velocity = angle_one * 1.2
        split_two = Asteroid(self.position.x, self.position.y, new_radius)
        split_two.velocity = angle_two * 1.2

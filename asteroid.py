import pygame
import constants
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius) 

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        
    def split(self):
        self.kill()
        if self.radius < constants.ASTEROID_MIN_RADIUS :
            return None
        else :
            log_event("asteroid_split")
            asteroid1_vector = self.velocity.rotate(random.uniform(20, 50))
            asteroid2_vector = self.velocity.rotate(random.uniform(-20, -50))
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = asteroid1_vector * 1.2
            asteroid2.velocity = asteroid2_vector * 1.2
            return [asteroid1, asteroid2]

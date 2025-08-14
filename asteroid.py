from circleshape import *
from constants import *
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius, 2)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            #Random angle
            random_angle = random.uniform(20, 50)
            
            #New velocities
            a = self.velocity.rotate(random_angle)
            b = self.velocity.rotate(-random_angle)

            #New Radius
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            #New asteroids
            asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_1.velocity = a * 1.2

            asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid_2.velocity = b * 1.2

    

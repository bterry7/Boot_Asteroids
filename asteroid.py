import pygame
from logger import log_event
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self,x: float, y: float, radius: float):
        super().__init__(x,y,radius)
        
    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity*dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            a = random.uniform(20,50)

            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(self.position[0],self.position[1],new_radius)
            new_asteroid1.velocity = self.velocity.rotate(a)*1.2
            new_asteroid2 = Asteroid(self.position[0],self.position[1],new_radius)
            new_asteroid2.velocity = self.velocity.rotate(-a)*1.2
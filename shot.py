import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH


class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y , SHOT_RADIUS)# radius naamswich ok, right? Wel hier input waarde.
        # self.x and-y niet nodig.

    def draw(self, screen):
        pygame.draw.circle(screen, "green", self.position, self.radius,  LINE_WIDTH)# terugkeer radius super. 

    def update(self, dt):
        self.position += self.velocity * dt


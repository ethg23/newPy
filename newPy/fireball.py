from helpers import scale
import pygame
import random

def load_surface():
        surface = (
            pygame.image
                .load("images/Fireball/Fireball_1.png")
                .convert_alpha()
        )

        return scale(surface, (20, 20))

class Fireball:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.rotation = 0
        self.y        = -40
        self.x        = 50

        self.surface         = load_surface()
        self.rotated_surface = self.surface
        self.rect            = self.surface.get_rect()
        self.rect.center     = (self.get_random_x(self.screen_width), self.y)

        self.fall_speed = self.get_random_speed()
        self.rotate_speed = self.fall_speed
    
    def get_random_x(self, screen_width):
        return random.randint(0, screen_width)

    def get_random_speed(self):
        return random.randint(100, 500)

    def reset(self):
        self.y = -40
        self.rect.center = (self.get_random_x(self.screen_width), self.y)
        self.rotate_speed = self.fall_speed = self.get_random_speed()

    def fall(self, delta_time):
        self.y += self.fall_speed * delta_time
        self.x += self.fall_speed * delta_time
        self.rect.center = (self.y, self.x)

    def update(self, delta_time):
        self.fall(delta_time)
        self.rotate(delta_time)

        if self.y > self.screen_height + 40:
            self.reset()
        elif self.x > self.screen_width + 40:
            self.reset()

    def rotate(self, delta_time):
        self.surface = pygame.transform.rotozoom(
            self.rotated_surface, 
            self.rotation, 
            1
        )
        self.rotation += self.rotate_speed * delta_time
        self.rect = self.surface.get_frect(center=self.rect.center)
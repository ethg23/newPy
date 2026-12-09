from helpers import scale
import pygame

def load_surface():
    surface = (
        pygame.image
            .load("images/WaterBall.png")
            .convert_alpha()
    )

    return scale(surface, (40, 40))

class Waterball:
    def __init__(self, screen_width,  screen_height, position):
            self.screen_width = screen_width
            self.screen_height = screen_height

            self.surface = load_surface()
            self.rect = self.surface.get_frect(center = position)

            self.speed = 800
            self.position = pygame.Vector2(position)
            self.direction = pygame.Vector2()

            self.set_direction()

    def update(self, delta_time):
        self.move(delta_time)

    def set_direction(self):
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())

        direction_x = mouse_pos.x - self.position.x
        direction_y = mouse_pos.y - self.position.y

        self.direction = pygame.Vector2(direction_x, direction_y).normalize()

    def move(self, delta_time):
        self.position.x += self.speed * self.direction.x * delta_time
        self.position.y += self.speed * self.direction.y * delta_time

        self.rect.center = self.position

    def delete(self, screen_width, screen_height):
        if self.direction > screen_width or screen_height:
            self.kill()

    def is_collide_with(self, other):
        return self.rect.colliderect(other.rect)
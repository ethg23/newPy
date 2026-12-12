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

    def update(self, delta_time, delete_waterball):
        self.move(delta_time)

        is_touched_left_edge = self.position.x < 0
        is_touched_right_edge = self.position.x > self.screen_width
        is_touched_up_edge = self.position.y < 0
        is_touched_down_edge = self.position.y > self.screen_height

        if (
            is_touched_left_edge or 
            is_touched_right_edge or 
            is_touched_up_edge or 
            is_touched_down_edge
            ):
                self.destroy(delete_waterball)

    def set_direction(self):
        mouse_pos = pygame.Vector2(pygame.mouse.get_pos())

        direction_x = mouse_pos.x - self.position.x
        direction_y = mouse_pos.y - self.position.y

        self.direction = pygame.Vector2(direction_x, direction_y).normalize()

    def move(self, delta_time):
        self.position.x += self.speed * self.direction.x * delta_time
        self.position.y += self.speed * self.direction.y * delta_time

        self.rect.center = self.position

    def is_collide_with(self, other):
        return self.rect.colliderect(other.rect)

    def destroy(self, delete_waterball):
            delete_waterball(self)
            del self
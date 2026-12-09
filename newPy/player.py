from helpers import scale

import pygame

def load_idle_surface():
    surface = (
        pygame.image
            .load("images/Player/Player_1.png")
            .convert_alpha()
    )

    return scale(surface, (80, 80))

# keys = pygame.key.get_pressed()

class Player:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.step          = pygame.Vector2()
        self.next_pos      = pygame.Vector2()
        self.speed         = 300
        self.frame_index   = 0
        self.flipped       = False

        self.idle = load_idle_surface()
        self.surface = self.idle
        self.rect = self.surface.get_rect()
        self.rect.center = (self.screen_width / 2, self.screen_height / 2)
        self.position = pygame.Vector2(self.rect.center)

        self.run_frames = []
        self.load_run_frames()


    def load_run_frames(self):
        for i in range(4):
            frame = (pygame.image
                    .load(f'images/Player/Player_Run_{i+1}.png')
                    .convert_alpha()
                )
            frame = scale(frame, (80, 80))
            self.run_frames.append(frame)

    def is_touched_left_edge(self):
     return self.next_pos.x < 30

    def is_touched_right_edge(self, screen_width):
        return self.next_pos.x > screen_width - 37

    def is_touched_top_edge(self):
        return self.next_pos.y < 30

    def is_touched_bottom_edge(self, screen_height):
        return self.next_pos.y > screen_height - 37

    def  play_run_animation(self, delta_time):
        self.frame_index += 10 * delta_time
        frame_index_int = int(self.frame_index % 4)
        
        self.surface = self.run_frames[frame_index_int]

    def play_idle_animation(self):
        self.frame_index = 0
        self.surface = self.idle

    def set_flip(self, value: bool):
        self.flipped = value

    def get_flipped_surface(self):
        return pygame.transform.flip(
            self.surface, 
            self.flipped, 
            False
            )

    def do_step(self, direction, delta_time):
        self.step = direction * self.speed * delta_time
        self.next_pos = self.position + self.step

    def is_touched_any_edge(self):
        return (
            self.is_touched_left_edge() or
            self.is_touched_right_edge(self.screen_width) or
            self.is_touched_top_edge() or
            self.is_touched_bottom_edge(self.screen_height)
        )

    def move(self):
        self.position += self.step
        self.rect.center = self.position

    # def shoot_WaterBall(self):
    #     self.Shoot = keys[pygame.K_SPACE]

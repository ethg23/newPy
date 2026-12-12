import pygame
from player import Player
from fireball import Fireball
from waterball import Waterball

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

display = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

running = True
clock = pygame.time.Clock()

def handle_events():
    global running

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            waterball = Waterball(
                SCREEN_WIDTH, 
                SCREEN_HEIGHT, 
                player.rect.center
            )
            waterballs.append(waterball)

def create_fireballs():
    fireball_list = list()
    for i in range(5):
        f = Fireball(SCREEN_WIDTH, SCREEN_HEIGHT)
        fireball_list.append(f)

    return fireball_list

def update_fireballs():
    global fireballs

    for fireball in fireballs:
        fireball.update(delta_time)

def update_waterballs():
    global waterballs

    for waterball in waterballs:
        waterball.update(delta_time, delete_waterball)

def render_objects():
    render_player()
    render_fireballs()
    render_waterballs()
    
def render_player():
    display.blit(
        player.get_flipped_surface(), 
        player.rect
    )

def render_fireballs():
    for fireball in fireballs:
        display.blit(fireball.surface, fireball.rect)

def render_waterballs():
    for waterball in waterballs:
        display.blit(waterball.surface, waterball.rect)

def handle_input():
    global direction

    set_direction()
    set_flip()
    
    if direction:
        direction = direction.normalize()
        player.play_run_animation(delta_time)
    else:
        player.play_idle_animation()

def set_direction():
    keys = pygame.key.get_pressed()
    
    direction.x = int(keys[pygame.K_RIGHT] or keys[pygame.K_d]) - int(keys[pygame.K_LEFT] or keys[pygame.K_a])
    direction.y = int(keys[pygame.K_DOWN] or keys[pygame.K_s]) - int(keys[pygame.K_UP] or keys[pygame.K_w])

def set_flip():
    if direction.x > 0:
        player.set_flip(False)
    elif direction.x < 0:
        player.set_flip(True)

def delete_waterball(waterball):
    index = waterballs.index(waterball)
    waterballs.pop(index)
    
def check_waterball_collision():
    for fireball in fireballs:
            for waterball in waterballs:
                if waterball.is_collide_with(fireball):
                    fireball.reset()
                    waterball.destroy(delete_waterball)


player = Player(SCREEN_WIDTH, SCREEN_HEIGHT)

fireballs = create_fireballs()

waterballs = list()

direction = pygame.Vector2(0, 0)

while running:
    delta_time = clock.tick() / 1000
    handle_events()

    display.fill("cyan")

    update_fireballs()
    update_waterballs()
    check_waterball_collision()

    handle_input()

    player.do_step(direction, delta_time)

    if player.is_touched_any_edge():
        continue

    player.move()

    render_objects()
    pygame.display.update()

pygame.quit()
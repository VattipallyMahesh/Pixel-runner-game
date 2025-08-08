import pygame
import sys
import random

pygame.init()
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pixel Runner")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 50)

gravity = 0
game_active = False
score = 0
start_time = 0

# Load images
sky = pygame.image.load('graphics/Sky.png')
ground = pygame.image.load('graphics/ground.png')
player_walk1 = pygame.image.load('graphics/Player/player_walk_1.png')
player_walk2 = pygame.image.load('graphics/Player/player_walk_2.png')
player_jump = pygame.image.load('graphics/Player/jump.png')
player_walk = [player_walk1, player_walk2]
player_index = 0
player_surface = player_walk[player_index]
player_rect = player_surface.get_rect(midbottom=(80, 300))
snail_1 = pygame.image.load('graphics/snail/snail1.png')
snail_2 = pygame.image.load('graphics/snail/snail2.png')
snail = [snail_1, snail_2]
snail_index = 0
obstacle_surface = snail[snail_index]
obstacles = []

obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer, 1500)

def display_score():
    current_time = int(pygame.time.get_ticks()/1000) - start_time
    score_surface = font.render(f'Score: {current_time}', True, (64, 64, 64))
    score_rect = score_surface.get_rect(center=(400, 50))
    screen.blit(score_surface, score_rect)
    return current_time

def obstacle_movement(obstacles_list):
    if obstacles_list:
        for obs in obstacles_list:
            obs.x -= 5
            screen.blit(obstacle_surface, obs)
        obstacles_list = [obs for obs in obstacles_list if obs.x > -100]
    return obstacles_list

def collisions(player, obstacles_list):
    for obs in obstacles_list:
        if player.colliderect(obs):
            return False
    return True

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if game_active:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and player_rect.bottom >= 300:
                gravity = -20
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks()/1000)
                obstacles.clear()
                player_rect.midbottom = (80, 300)
                gravity = 0
        if event.type == obstacle_timer and game_active:
            obstacle_rect = obstacle_surface.get_rect(midbottom=(random.randint(900, 1100), 300))
            obstacles.append(obstacle_rect)

    if game_active:
        screen.blit(sky, (0, 0))
        screen.blit(ground, (0, 300))
        score = display_score()
        gravity += 1
        player_rect.y += gravity
        if player_rect.bottom >= 300:
            player_rect.bottom = 300
        screen.blit(player_surface, player_rect)
        obstacles = obstacle_movement(obstacles)
        game_active = collisions(player_rect, obstacles)
    else:
        screen.fill((94, 129, 162))
        msg = font.render('Press SPACE to Run!', True, (255, 255, 255))
        screen.blit(msg, msg.get_rect(center=(400, 200)))
        score_msg = font.render(f'Your Score: {score}', True, (255, 255, 255))
        screen.blit(score_msg, score_msg.get_rect(center=(400, 250)))

    pygame.display.update()
    clock.tick(60)
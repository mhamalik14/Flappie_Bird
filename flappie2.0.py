import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Define Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Set up the Display
screen_width = 800
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption('Flappy Bird')

# Set up the Clock
clock = pygame.time.Clock()

# Set up the Player
player_size = 20
player_pos = [100, 100]
player_vel = 0
gravity = 0.5
jump_height = -10

# Set up the Pipes
pipe_width = 100
pipe_gap = 200
pipe_speed = 3
pipes = []

# Initialize Score
score = 0

def create_pipe():
    pipe_height = random.randint(50, 250)
    pipe = {
        'x': screen_width,
        'top_height': pipe_height,
        'bottom_height': screen_height - pipe_height - pipe_gap
    }
    pipes.append(pipe)

def draw_pipes():
    for pipe in pipes:
        top_pipe_rect = pygame.Rect(pipe['x'], 0, pipe_width, pipe['top_height'])
        bottom_pipe_rect = pygame.Rect(pipe['x'], screen_height - pipe['bottom_height'], pipe_width, pipe['bottom_height'])
        pygame.draw.rect(screen, GREEN, top_pipe_rect)
        pygame.draw.rect(screen, GREEN, bottom_pipe_rect)

def update_pipes():
    if pipes:
        for pipe in pipes:
            pipe['x'] -= pipe_speed

        if pipes[0]['x'] < -pipe_width:
            pipes.pop(0)

    while len(pipes) < 5:
        create_pipe()


def reset_game():
    global player_pos, player_vel, pipes, score
    player_pos = [100, 100]
    player_vel = 0
    pipes = []
    score = 0

# Main Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player_vel = jump_height

    player_vel += gravity
    player_pos[1] += player_vel

    if player_pos[1] < 0:
        player_pos[1] = 0
        player_vel = 0
    if player_pos[1] > screen_height - player_size:
        player_pos[1] = screen_height - player_size
        player_vel = 0

    # Check for Collision
    player_rect = pygame.Rect(player_pos[0], player_pos[1], player_size, player_size)
    for pipe in pipes:
        top_pipe_rect = pygame.Rect(pipe['x'], 0, pipe_width, pipe['top_height'])
        bottom_pipe_rect = pygame.Rect(pipe['x'], screen_height - pipe['bottom_height'], pipe_width, pipe['bottom_height'])

        if player_rect.colliderect(top_pipe_rect) or player_rect.colliderect(bottom_pipe_rect):
            reset_game()
            break

    if pipes and player_pos[0] > pipes[0]['x'] + pipe_width:
        score += 1
        pipes.pop(0)

    # Draw Screen
    screen.fill(BLACK)
    draw_pipes()

    # Draw Player
    pygame.draw.rect(screen, RED, (player_pos[0], player_pos[1], player_size, player_size))

    # Update Pipes
    update_pipes()

    # Display Score
    font = pygame.font.Font(None, 36)
    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (10, 10))

    # Update Display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

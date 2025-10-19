import pygame
import random
import sys

pygame.init()


WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball Game")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

player_width, player_height = 100, 20
player = pygame.Rect(350, 560, player_width, player_height)


ball_radius = 20
ball_x = random.randint(ball_radius, WIDTH - ball_radius)
ball_y = 0
ball_speed = 5


score = 0
font = pygame.font.Font(None, 36)
clock = pygame.time.Clock()


while True:
  
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 7
    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 7


    ball_y += ball_speed


    if player.top < ball_y + ball_radius < player.bottom and player.left < ball_x < player.right:
        ball_y = 0
        ball_x = random.randint(ball_radius, WIDTH - ball_radius)
        score += 1
        ball_speed += 0.8


    if ball_y > HEIGHT:
        score = 0
        ball_y = 0
        ball_x = random.randint(ball_radius, WIDTH - ball_radius)
        ball_speed = 5


    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.circle(screen, RED, (ball_x, ball_y), ball_radius)
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

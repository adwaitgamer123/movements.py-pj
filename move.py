import pygame
import sys


pygame.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600


WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)


screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Game with Rectangular Sprites")


clock = pygame.time.Clock()


RECT_WIDTH = 50
RECT_HEIGHT = 50

player_rect = pygame.Rect(100, 100, RECT_WIDTH, RECT_HEIGHT)


static_rect = pygame.Rect(400, 300, RECT_WIDTH, RECT_HEIGHT)


SPEED = 5


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        player_rect.y -= SPEED
    if keys[pygame.K_DOWN]:
        player_rect.y += SPEED
    if keys[pygame.K_LEFT]:
        player_rect.x -= SPEED
    if keys[pygame.K_RIGHT]:
        player_rect.x += SPEED


    player_rect.x = max(0, min(SCREEN_WIDTH - RECT_WIDTH, player_rect.x))
    player_rect.y = max(0, min(SCREEN_HEIGHT - RECT_HEIGHT, player_rect.y))


    screen.fill(WHITE)


    pygame.draw.rect(screen, BLUE, player_rect)
    pygame.draw.rect(screen, RED, static_rect)


    pygame.display.flip()

    clock.tick(60)


pygame.quit()
sys.exit()

import pygame
import random

pygame.init()

# SCREEN
WIDTH, HEIGHT = 500, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")

# COLORS
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# PLAYER
player_x = 220
player_y = 500
player_speed = 5
player_shield = False

# BULLETS
bullets = []

# ENEMIES
enemies = []
enemy_timer = 0

# POWERUPS
powerups = []

# SCORE
score = 0

# FONT
font = pygame.font.Font(None, 30)

# BUTTONS
shoot_btn = pygame.Rect(20, 540, 120, 40)
shield_btn = pygame.Rect(180, 540, 120, 40)
speed_btn = pygame.Rect(340, 540, 120, 40)

# SHOOT FUNCTION
def shoot_bullet():
    bullets.append([player_x + 20, player_y])

# GAME LOOP
running = True
clock = pygame.time.Clock()

while running:
    screen.fill(BLACK)

    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse = pygame.mouse.get_pos()

            if shoot_btn.collidepoint(mouse):
                shoot_bullet()

            if shield_btn.collidepoint(mouse):
                player_shield = True

            if speed_btn.collidepoint(mouse):
                player_speed = 8

    # KEY MOVEMENT
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # BULLETS MOVE
    for bullet in bullets[:]:
        bullet[1] -= 7
        if bullet[1] < 0:
            bullets.remove(bullet)

    # ENEMY SPAWN
    enemy_timer += 1
    if enemy_timer > 50:
        enemies.append([random.randint(0, WIDTH - 40), 0])
        enemy_timer = 0

    # ENEMY MOVE
    for enemy in enemies[:]:
        enemy[1] += 3

        # COLLISION WITH BULLET
        for bullet in bullets[:]:
            if enemy[0] < bullet[0] < enemy[0] + 40 and enemy[1] < bullet[1] < enemy[1] + 40:
                enemies.remove(enemy)
                bullets.remove(bullet)
                score += 10
                break

    # DRAW PLAYER
    pygame.draw.rect(screen, GREEN, (player_x, player_y, 40, 40))

    # DRAW BULLETS
    for bullet in bullets:
        pygame.draw.rect(screen, WHITE, (bullet[0], bullet[1], 5, 10))

    # DRAW ENEMIES
    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], 40, 40))

    # DRAW BUTTONS
    pygame.draw.rect(screen, BLUE, shoot_btn)
    pygame.draw.rect(screen, GREEN, shield_btn)
    pygame.draw.rect(screen, RED, speed_btn)

    # BUTTON TEXT
    screen.blit(font.render("SHOOT", True, BLACK), (shoot_btn.x + 20, shoot_btn.y + 10))
    screen.blit(font.render("SHIELD", True, BLACK), (shield_btn.x + 15, shield_btn.y + 10))
    screen.blit(font.render("SPEED", True, BLACK), (speed_btn.x + 25, speed_btn.y + 10))

    # SCORE
    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
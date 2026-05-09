import pygame
import random
from player import Player
from enemy import Enemy
from bullet import Bullet

shoot_btn = pygame.Rect(50, 500, 120, 50)
shield_btn = pygame.Rect(200, 500, 120, 50)
speed_btn = pygame.Rect(350, 500, 120, 50)

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.player = Player(475, 600)
        self.enemies = []
        self.bullets = []
        self.score = 0
        self.font = pygame.font.Font(None, 36)
        self.game_over = False
        
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not self.game_over:
                bullet = Bullet(self.player.x + 23, self.player.y)
                self.bullets.append(bullet)
    
    def spawn_enemy(self):
        if random.randint(1, 30) == 1 and len(self.enemies) < 8:
            self.enemies.append(Enemy())
    
    def update(self):
        if self.game_over:
            return
        
        keys = pygame.key.get_pressed()
        self.player.move(keys)
        
        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.y < 0:
                self.bullets.remove(bullet)
        
        # Update enemies
        for enemy in self.enemies[:]:
            enemy.update()
            if enemy.y > 700:
                self.enemies.remove(enemy)
            
            # Collision with player
            if enemy.rect.colliderect(self.player.rect):
                self.game_over = True
        
        # Bullet-enemy collisions
        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.rect.colliderect(enemy.rect):
                    self.bullets.remove(bullet)
                    self.enemies.remove(enemy)
                    self.score += 10
                    break
        
        self.spawn_enemy()
    
    def draw(self):
        self.screen.fill((0, 0, 50))  # Dark space background
        
        if not self.game_over:
            self.player.draw(self.screen)
            for enemy in self.enemies:
                enemy.draw(self.screen)
            for bullet in self.bullets:
                bullet.draw(self.screen)
            
            # Score
            score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
            self.screen.blit(score_text, (10, 10))
        else:
            # Game Over screen
            game_over_text = self.font.render("GAME OVER!", True, (255, 0, 0))
            final_score = self.font.render(f"Final Score: {self.score}", True, (255, 255, 255))
            restart_text = self.font.render("Press R to Restart", True, (0, 255, 0))
            self.screen.blit(game_over_text, (400, 300))
            self.screen.blit(final_score, (380, 350))
            self.screen.blit(restart_text, (350, 400))
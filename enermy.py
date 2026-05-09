import pygame
import random

class Enemy:
    def __init__(self):
        self.x = random.randint(0, 950)
        self.y = -50
        self.width = 40
        self.height = 30
        self.speed = random.randint(2, 5)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
    
    def update(self):
        self.y += self.speed
        self.rect.y = self.y
    
    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)
        pygame.draw.rect(screen, (255, 255, 0), (self.x+5, self.y+5, 30, 20))
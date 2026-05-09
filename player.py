import pygame

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 40
        self.speed = 5
        self.rect = pygame.Rect(x, y, self.width, self.height)
    
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < 950:
            self.x += self.speed
        if keys[pygame.K_UP] and self.y > 0:
            self.y -= self.speed
        if keys[pygame.K_DOWN] and self.y < 660:
            self.y += self.speed
        self.rect.x = self.x
        self.rect.y = self.y
    
    def draw(self, screen):
        # Simple triangle ship
        points = [(self.x+25, self.y), (self.x, self.y+self.height), 
                  (self.x+self.width, self.y+self.height)]
        pygame.draw.polygon(screen, (0, 255, 255), points)
        
import pygame
import math
from constants import *

class Target:
    def __init__(self, x, y, radius=30):
        self.x = x
        self.y = y
        self.radius = radius
        self.hit = False
        
    def check_collision(self, projectile):
        if projectile.active:
            distance = math.sqrt((projectile.x - self.x)**2 + (projectile.y - self.y)**2)
            if distance < self.radius + projectile.radius:
                self.hit = True
                return True
        return False
    
    def draw(self, screen):
        if not self.hit:
            # Draw target rings
            colors = [RED, WHITE, RED, WHITE, RED]
            for i, color in enumerate(colors):
                radius = self.radius - (i * (self.radius // 5))
                if radius > 0:
                    pygame.draw.circle(screen, color, (self.x, self.y), radius)
            pygame.draw.circle(screen, BLACK, (self.x, self.y), self.radius, 2)
        else:
            # Draw explosion effect
            pygame.draw.circle(screen, YELLOW, (self.x, self.y), self.radius + 10)
            pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.radius + 5)

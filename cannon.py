import pygame
import math
from constants import *
from bullet_types import BULLET_TYPES, BULLET_TYPE_KEYS
from projectile import Projectile

class Cannon:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.base_radius = 20
        self.barrel_length = 50
        self.angle = 45  # Degrees
        self.power = 30  # Initial speed
        self.max_power = 100
        self.min_power = 10
        self.selected_bullet_type = 'human'  # Default bullet type
        self.bullet_type_index = 0  # Index for cycling through bullet types
        
    def adjust_angle(self, delta):
        self.angle = max(0, min(90, self.angle + delta))
    
    def adjust_power(self, delta):
        self.power = max(self.min_power, min(self.max_power, self.power + delta))
    
    def select_bullet_type(self, bullet_type_key):
        """Select a bullet type by key"""
        if bullet_type_key in BULLET_TYPES:
            self.selected_bullet_type = bullet_type_key
            self.bullet_type_index = BULLET_TYPE_KEYS.index(bullet_type_key)
    
    def cycle_bullet_type(self, direction=1):
        """Cycle through available bullet types"""
        self.bullet_type_index = (self.bullet_type_index + direction) % len(BULLET_TYPE_KEYS)
        self.selected_bullet_type = BULLET_TYPE_KEYS[self.bullet_type_index]
    
    def fire(self):
        rads = math.radians(self.angle)
        start_x = self.x + math.cos(rads) * self.barrel_length
        start_y = self.y - math.sin(rads) * self.barrel_length
        return Projectile(start_x, start_y, self.power, self.angle, self.selected_bullet_type)
    
    def draw(self, screen):
        # Draw cannon base
        pygame.draw.circle(screen, GRAY, (self.x, self.y), self.base_radius)
        pygame.draw.circle(screen, BLACK, (self.x, self.y), self.base_radius, 2)
        
        # Draw cannon barrel
        rads = math.radians(self.angle)
        end_x = self.x + math.cos(rads) * self.barrel_length
        end_y = self.y - math.sin(rads) * self.barrel_length
        
        pygame.draw.line(screen, GRAY, (self.x, self.y), (end_x, end_y), 15)
        pygame.draw.line(screen, BLACK, (self.x, self.y), (end_x, end_y), 3)
        
        # Draw power indicator
        power_bar_width = 100
        power_bar_height = 10
        power_bar_x = self.x - power_bar_width // 2
        power_bar_y = self.y + self.base_radius + 10
        
        # Background
        pygame.draw.rect(screen, BLACK, (power_bar_x - 2, power_bar_y - 2, 
                                        power_bar_width + 4, power_bar_height + 4))
        # Fill based on power
        power_fill = int((self.power / self.max_power) * power_bar_width)
        pygame.draw.rect(screen, GREEN, (power_bar_x, power_bar_y, power_fill, power_bar_height))
        
        # Draw current bullet preview
        bullet_data = BULLET_TYPES[self.selected_bullet_type]
        bullet_preview_x = self.x - 15
        bullet_preview_y = self.y - self.base_radius - 35
        
        # Draw bullet icon
        pygame.draw.circle(screen, bullet_data['color'], (bullet_preview_x, bullet_preview_y), 
                          min(bullet_data['radius'], 10))

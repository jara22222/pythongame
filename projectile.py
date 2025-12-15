import pygame
import math
from constants import *
from bullet_types import BULLET_TYPES

class Projectile:
    def __init__(self, x, y, speed, angle, bullet_type='human'):
        self.start_x = x
        self.start_y = y
        self.x = x
        self.y = y
        self.bullet_type_key = bullet_type
        self.bullet_data = BULLET_TYPES.get(bullet_type, BULLET_TYPES['human'])
        
        # Load bullet image if it's human type
        self.image = None
        if bullet_type == 'human':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'human.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (60, 60))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'tires':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'tire.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (40, 40))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'iron':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'ironball.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (40, 40))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'rock':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'rock.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (45, 45))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'cannonball':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'cannonball.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (40, 40))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'basketball':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'basketball.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (50, 50))
            except:
                # Fallback to drawing if image not found
                pass
        elif bullet_type == 'feather':
            try:
                # Use absolute path
                import os
                current_dir = os.path.dirname(os.path.abspath(__file__))
                image_path = os.path.join(current_dir, 'assets', 'bullets', 'feather.png')
                
                self.image = pygame.image.load(image_path)
                # Convert for better performance and handle transparency
                self.image = self.image.convert_alpha()
                # Scale image to appropriate size
                self.image = pygame.transform.scale(self.image, (50, 50))
            except:
                # Fallback to drawing if image not found
                pass
        
        # Use bullet type properties
        self.radius = self.bullet_data['radius']
        # Gravity affected by bullet weight
        self.gravity = GRAVITY * self.bullet_data['gravity_mult']
        self.weight = self.bullet_data['weight']
        self.air_resistance = 1.0  # Default air resistance
        self.trail = []  # Store positions for trail effect
        
        # Convert angle to radians for math functions
        rads = math.radians(angle)
        
        # Calculate initial velocities
        # Negative for y because Pygame Y coordinates increase downward
        self.x_vel = speed * math.cos(rads)
        self.y_vel = -speed * math.sin(rads)
        
        self.active = True
        
    def update(self, wind=0):
        if not self.active:
            return (self.x, self.y)
        
        # Apply wind to horizontal velocity (affects lighter objects more)
        wind_effect = wind * (1.0 / self.weight)
        self.x_vel += wind_effect
        
        # Apply air resistance (higher air_resistance value = more drag = slower)
        # Invert the relationship: higher air_resistance means less velocity retention
        drag_factor = 1.0 / (1.0 + self.air_resistance * 0.0001)  # Subtle air resistance
        self.x_vel *= drag_factor
        
        # Apply gravity to vertical velocity
        self.y_vel += self.gravity
        
        # Update position
        self.x += self.x_vel
        self.y += self.y_vel
        
        # Add current position to trail (limit trail length)
        self.trail.append((int(self.x), int(self.y)))
        max_trail = 50 if self.weight > 1.0 else 80  # Lighter objects have longer trails
        if len(self.trail) > max_trail:
            self.trail.pop(0)
        
        # Check if projectile is off screen or hit ground
        if self.y > SCREEN_HEIGHT - GROUND_HEIGHT:
            self.active = False
        if self.x < 0 or self.x > SCREEN_WIDTH:
            self.active = False
        if self.y < 0:
            self.active = False
            
        return (self.x, self.y)
    
    def draw(self, screen):
        if not self.active:
            return
            
        trail_color = self.bullet_data['trail_color']
        
        # Draw trail with bullet-specific color
        for i, (trail_x, trail_y) in enumerate(self.trail):
            # Fade effect for trail
            if len(self.trail) > 0:
                fade_ratio = i / len(self.trail)
                alpha = int(255 * fade_ratio)
                trail_radius = max(1, int(self.radius * fade_ratio))
                if 0 <= trail_x <= SCREEN_WIDTH and 0 <= trail_y <= SCREEN_HEIGHT:
                    # Create faded trail color
                    faded_color = tuple(min(255, max(0, int(c * fade_ratio))) for c in trail_color)
                    pygame.draw.circle(screen, faded_color, (trail_x, trail_y), trail_radius)
        
        # Draw projectile with detailed representation based on type
        if 0 <= self.x <= SCREEN_WIDTH and 0 <= self.y <= SCREEN_HEIGHT:
            self.draw_detailed_projectile(screen)
    
    def draw_detailed_projectile(self, screen):
        """Draw detailed representation of the projectile based on its type"""
        x, y = int(self.x), int(self.y)
        bullet_type = self.bullet_type_key
        
        if bullet_type == 'human':
            self.draw_human(screen, x, y)
        elif bullet_type == 'tires':
            self.draw_tires(screen, x, y)
        elif bullet_type == 'iron':
            self.draw_iron_ball(screen, x, y)
        elif bullet_type == 'rock':
            self.draw_rock(screen, x, y)
        elif bullet_type == 'cannonball':
            self.draw_cannonball(screen, x, y)
        elif bullet_type == 'basketball':
            self.draw_basketball(screen, x, y)
        elif bullet_type == 'feather':
            self.draw_feather(screen, x, y)
        else:
            # Fallback to simple circle
            pygame.draw.circle(screen, self.bullet_data['color'], (x, y), self.radius)
    
    def draw_human(self, screen, x, y):
        """Draw human bullet using cannon image without rotation"""
        if self.image:
            # Don't rotate - keep landscape orientation
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original stick figure if image not loaded
            # Head
            pygame.draw.circle(screen, PEACH, (x, y - 2), 3)
            pygame.draw.circle(screen, BLACK, (x, y - 2), 3, 1)
            
            # Body
            pygame.draw.line(screen, PEACH, (x, y + 1), (x, y + 6), 2)
            
            # Arms
            pygame.draw.line(screen, PEACH, (x - 3, y + 2), (x + 3, y + 2), 2)
            
            # Legs
            pygame.draw.line(screen, PEACH, (x, y + 6), (x - 2, y + 10), 2)
            pygame.draw.line(screen, PEACH, (x, y + 6), (x + 2, y + 10), 2)
    
    def draw_tires(self, screen, x, y):
        """Draw tires using tire image"""
        if self.image:
            # Don't rotate - keep original orientation like human bullet
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original tire drawing if image not loaded
            # Outer tire
            pygame.draw.circle(screen, BLACK, (x, y), self.radius)
            pygame.draw.circle(screen, GRAY, (x, y), self.radius - 2)
            
            # Inner rim
            pygame.draw.circle(screen, DARK_GRAY, (x, y), self.radius // 2)
            pygame.draw.circle(screen, BLACK, (x, y), self.radius // 2, 1)
            
            # Tire tread pattern
            for angle in range(0, 360, 45):
                import math
                rad = math.radians(angle)
                x1 = x + int(math.cos(rad) * (self.radius - 3))
                y1 = y + int(math.sin(rad) * (self.radius - 3))
                x2 = x + int(math.cos(rad) * (self.radius - 1))
                y2 = y + int(math.sin(rad) * (self.radius - 1))
                pygame.draw.line(screen, BLACK, (x1, y1), (x2, y2), 1)
    
    def draw_iron_ball(self, screen, x, y):
        """Draw iron ball using ironball image"""
        if self.image:
            # Don't rotate - keep original orientation like human and tire bullets
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original iron ball drawing if image not loaded
            # Main ball with gradient effect
            pygame.draw.circle(screen, SILVER, (x, y), self.radius)
            pygame.draw.circle(screen, WHITE, (x - 2, y - 2), self.radius // 3)
            pygame.draw.circle(screen, GRAY, (x, y), self.radius, 2)
            
            # Metallic shine
            pygame.draw.circle(screen, WHITE, (x - 1, y - 1), 2)
    
    def draw_rock(self, screen, x, y):
        """Draw rock using rock image"""
        if self.image:
            # Don't rotate - keep original orientation like other bullet images
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original rock drawing if image not loaded
            # Create irregular rock shape using multiple circles
            points = []
            for angle in range(0, 360, 30):
                import math
                rad = math.radians(angle)
                # Add some randomness to make it look like a rock
                radius_variation = self.radius + int(math.sin(angle * 0.5) * 2)
                px = x + int(math.cos(rad) * radius_variation)
                py = y + int(math.sin(rad) * radius_variation)
                points.append((px, py))
            
            # Draw the irregular rock shape
            if len(points) > 2:
                pygame.draw.polygon(screen, GRAY, points)
                pygame.draw.polygon(screen, BLACK, points, 2)
        
        # Add some texture
        pygame.draw.circle(screen, BLACK, (x - 2, y - 1), 2)
        pygame.draw.circle(screen, BLACK, (x + 1, y + 2), 1)
    
    def draw_cannonball(self, screen, x, y):
        """Draw cannonball using cannonball image"""
        if self.image:
            # Don't rotate - keep original orientation like other bullet images
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original cannonball drawing if image not loaded
            # Main ball
            pygame.draw.circle(screen, DARK_GRAY, (x, y), self.radius)
            
            # Cannonball texture lines
            pygame.draw.line(screen, BLACK, (x - self.radius + 2, y), (x + self.radius - 2, y), 2)
            pygame.draw.line(screen, BLACK, (x, y - self.radius + 2), (x, y + self.radius - 2), 2)
            
            # Fuse/spark hole
            pygame.draw.circle(screen, BLACK, (x, y), 2)
    
    def draw_basketball(self, screen, x, y):
        """Draw basketball using basketball image"""
        if self.image:
            # Don't rotate - keep original orientation like other bullet images
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original basketball drawing if image not loaded
            # Main ball
            pygame.draw.circle(screen, ORANGE, (x, y), self.radius)
            
            # Basketball lines
            pygame.draw.arc(screen, BLACK, (x - self.radius, y - self.radius, self.radius * 2, self.radius * 2), 0, math.pi, 2)
            pygame.draw.line(screen, BLACK, (x - self.radius, y), (x + self.radius, y), 2)
            pygame.draw.line(screen, BLACK, (x, y - self.radius), (x, y + self.radius), 2)
            
            # Basketball texture dots
            pygame.draw.circle(screen, BLACK, (x - 3, y - 3), 1)
            pygame.draw.circle(screen, BLACK, (x + 3, y - 3), 1)
    
    def draw_feather(self, screen, x, y):
        """Draw feather using feather image"""
        if self.image:
            # Don't rotate - keep original orientation like other bullet images
            # Get the rect and center it on the projectile position
            rect = self.image.get_rect(center=(x, y))
            
            # Draw the image
            screen.blit(self.image, rect)
        else:
            # Fallback to original feather drawing if image not loaded
            # Feather shaft
            pygame.draw.line(screen, WHITE, (x - 4, y), (x + 4, y), 2)
            
            # Feather vanes
            for i in range(-3, 4, 2):
                pygame.draw.line(screen, WHITE, (x + i, y), (x + i - 1, y - 3), 1)
                pygame.draw.line(screen, WHITE, (x + i, y), (x + i + 1, y - 3), 1)
            
            # Feather outline
            pygame.draw.line(screen, (200, 200, 200), (x - 4, y), (x - 5, y - 2), 1)
            pygame.draw.line(screen, (200, 200, 200), (x + 4, y), (x + 5, y - 2), 1)

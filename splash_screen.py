import pygame

# Colors (matching the projectile game theme)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 200)  # Blue for how to play button
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (128, 128, 128)
SKY_BLUE = (135, 206, 235)  # Same as game background
GRID_COLOR = (120, 190, 220)  # Lighter blue for grid
YELLOW = (255, 255, 0)  # Same as game yellow

class SplashScreen:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.font_title = pygame.font.Font(None, 72)
        self.font_subtitle = pygame.font.Font(None, 36)
        self.font_button = pygame.font.Font(None, 28)
        self.font_instructions = pygame.font.Font(None, 20)
        
        # Button properties
        self.button_width = 250
        self.button_height = 60
        self.button_x = (screen_width - self.button_width) // 2
        self.button_y = (screen_height - self.button_height) // 2 + 60
        self.button_rect = pygame.Rect(self.button_x, self.button_y, self.button_width, self.button_height)
        
        # How to play button properties
        self.how_to_button_width = 250
        self.how_to_button_height = 50
        self.how_to_button_x = (screen_width - self.how_to_button_width) // 2
        self.how_to_button_y = self.button_y + self.button_height + 20
        self.how_to_button_rect = pygame.Rect(self.how_to_button_x, self.how_to_button_y, self.how_to_button_width, self.how_to_button_height)
        self.how_to_is_hovered = False
        
        # Colors for button states
        self.button_color = RED
        self.button_hover_color = (200, 0, 0)  # Darker red for hover
        self.button_text_color = WHITE
        self.is_hovered = False
        
        # How to play button colors
        self.how_to_button_color = BLUE
        self.how_to_button_hover_color = (0, 80, 160)  # Darker blue for hover
        self.how_to_button_text_color = WHITE
        
        # Animation variables for projectile
        self.projectile_x = 50  # Starting x position
        self.projectile_y = screen_height - 100  # Starting y position (above ground)
        self.projectile_vx = 3.0  # Horizontal velocity
        self.projectile_vy = -8.0  # Initial vertical velocity (upward)
        self.gravity = 0.3  # Gravity for animation
        self.trail_points = []  # Store trail positions
        self.max_trail_length = 20
        
    def draw_grid_background(self, screen):
        """Draw blue background with grid pattern and ground"""
        # Sky background
        screen.fill(SKY_BLUE)
        
        # Draw grid lines (only in sky area)
        grid_spacing = 30
        ground_height = 50  # Same as game
        sky_height = self.screen_height - ground_height
        
        for x in range(0, self.screen_width, grid_spacing):
            pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, sky_height), 1)
        for y in range(0, sky_height, grid_spacing):
            pygame.draw.line(screen, GRID_COLOR, (0, y), (self.screen_width, y), 1)
        
        # Draw ground (same as game)
        ground_rect = pygame.Rect(0, self.screen_height - ground_height, self.screen_width, ground_height)
        pygame.draw.rect(screen, GREEN, ground_rect)
        
        # Ground details (same as game)
        for i in range(0, self.screen_width, 50):
            pygame.draw.line(screen, (0, 100, 0), 
                           (i, self.screen_height - ground_height),
                           (i + 25, self.screen_height - ground_height - 5), 2)
        
    def draw_play_icon(self, screen, x, y, size):
        """Draw a play icon"""
        # Triangle play symbol
        points = [
            (x, y),
            (x, y + size),
            (x + size * 0.866, y + size // 2)  # Equilateral triangle
        ]
        pygame.draw.polygon(screen, WHITE, points)
        
    def update_animation(self):
        """Update projectile animation with physics"""
        # Update projectile position
        self.projectile_x += self.projectile_vx
        self.projectile_y += self.projectile_vy
        
        # Apply gravity to vertical velocity
        self.projectile_vy += self.gravity
        
        # Add current position to trail
        self.trail_points.append((int(self.projectile_x), int(self.projectile_y)))
        
        # Limit trail length
        if len(self.trail_points) > self.max_trail_length:
            self.trail_points.pop(0)
        
        # Reset projectile if it goes off screen or hits ground
        ground_height = 50
        if self.projectile_x > self.screen_width or self.projectile_y > self.screen_height - ground_height:
            self.projectile_x = 50
            self.projectile_y = self.screen_height - 100
            self.projectile_vx = 3.0
            self.projectile_vy = -8.0
            self.trail_points = []
        
    def draw_trajectory_preview(self, screen):
        """Draw animated projectile trajectory preview"""
        # Draw trail
        for i, point in enumerate(self.trail_points):
            # Fade effect for trail
            if len(self.trail_points) > 0:
                fade_ratio = i / len(self.trail_points)
                alpha = int(255 * fade_ratio)
                trail_radius = max(1, int(6 * fade_ratio))
                if 0 <= point[0] <= self.screen_width and 0 <= point[1] <= self.screen_height:
                    # Create faded trail color
                    faded_color = tuple(int(c * fade_ratio) for c in WHITE)
                    pygame.draw.circle(screen, faded_color, point, trail_radius)
        
        # Draw projectile (yellow circle)
        if 0 <= self.projectile_x <= self.screen_width and 0 <= self.projectile_y <= self.screen_height:
            pygame.draw.circle(screen, YELLOW, (int(self.projectile_x), int(self.projectile_y)), 8)
        
    def handle_event(self, event):
        """Handle mouse events for the play button and how to play button"""
        if event.type == pygame.MOUSEMOTION:
            # Check if mouse is over start button
            self.is_hovered = self.button_rect.collidepoint(event.pos)
            # Check if mouse is over how to play button
            self.how_to_is_hovered = self.how_to_button_rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN:
            # Check if start button was clicked
            if self.button_rect.collidepoint(event.pos):
                return True  # Signal to start game
            # Check if how to play button was clicked
            elif self.how_to_button_rect.collidepoint(event.pos):
                return "how_to_play"  # Signal to show how to play modal
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "exit"  # Signal to show exit modal
        return False
    
    def draw(self, screen):
        """Draw the splash screen"""
        # Draw grid background
        self.draw_grid_background(screen)
        
        # Title
        title_text = self.font_title.render("PROJECTILE MOTION", True, WHITE)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 180))
        screen.blit(title_text, title_rect)
        
        # Subtitle
        subtitle_text = self.font_subtitle.render("PHYSICS GAME", True, LIGHT_GRAY)
        subtitle_rect = subtitle_text.get_rect(center=(self.screen_width // 2, 230))
        screen.blit(subtitle_text, subtitle_rect)
        
        # Draw start button
        button_color = self.button_hover_color if self.is_hovered else self.button_color
        pygame.draw.rect(screen, button_color, self.button_rect, border_radius=12)
        
        # Play icon on the left side of button
        icon_x = self.button_x + 25
        icon_y = self.button_y + (self.button_height - 20) // 2
        self.draw_play_icon(screen, icon_x, icon_y, 20)
        
        # Button text
        button_text = self.font_button.render("START", True, self.button_text_color)
        # Center the text properly within the button, accounting for the icon space
        text_center_x = self.button_x + self.button_width // 2 + 10  # Reduced gap with icon
        button_text_rect = button_text.get_rect(center=(text_center_x, self.button_y + self.button_height // 2))
        screen.blit(button_text, button_text_rect)
        
        # Draw how to play button
        how_to_button_color = self.how_to_button_hover_color if self.how_to_is_hovered else self.how_to_button_color
        pygame.draw.rect(screen, how_to_button_color, self.how_to_button_rect, border_radius=12)
        
        # How to play button text
        how_to_button_text = self.font_button.render("HOW TO PLAY", True, self.how_to_button_text_color)
        how_to_button_text_rect = how_to_button_text.get_rect(center=self.how_to_button_rect.center)
        screen.blit(how_to_button_text, how_to_button_text_rect)
        
        
        
        # Draw trajectory preview
        self.draw_trajectory_preview(screen)

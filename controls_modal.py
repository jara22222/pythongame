import pygame

# Earth Theme Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK_GRAY = (64, 64, 64)
LIGHT_GRAY = (200, 200, 200)
GREEN = (34, 139, 34)  # Forest green
DARK_GREEN = (0, 100, 0)  # Dark forest green
BROWN = (139, 69, 19)  # Earth brown
LIGHT_BROWN = (205, 133, 63)  # Light earth brown
YELLOW = (255, 215, 0)  # Earthy yellow
BLUE = (0, 100, 200)  # Sky blue
SKY_BLUE = (135, 206, 235)  # Light sky blue
RED = (200, 50, 50)  # Earth red
ORANGE = (255, 140, 0)  # Earth orange

class ControlsModal:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.font_title = pygame.font.Font(None, 56)
        self.font_category = pygame.font.Font(None, 28)
        self.font_controls = pygame.font.Font(None, 24)
        self.font_button = pygame.font.Font(None, 22)
        
        # Modal dimensions with proper proportions
        self.modal_width = 600
        self.modal_height = 500
        self.modal_x = (screen_width - self.modal_width) // 2
        self.modal_y = (screen_height - self.modal_height) // 2
        
        # Content padding and margins
        self.padding = 40
        self.content_width = self.modal_width - (self.padding * 2)
        self.line_spacing = 30
        self.category_spacing = 20
        
        # Button dimensions
        self.button_width = 140
        self.button_height = 45
        
    def draw(self, screen):
        """Draw controls instruction modal with improved design"""
        # Semi-transparent overlay
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        screen.blit(overlay, (0, 0))
        
        # Modal background with Earth theme
        modal_rect = pygame.Rect(self.modal_x, self.modal_y, self.modal_width, self.modal_height)
        pygame.draw.rect(screen, LIGHT_BROWN, modal_rect, border_radius=20)
        pygame.draw.rect(screen, DARK_GREEN, modal_rect, border_radius=20, width=4)
        
        # Add subtle shadow effect
        shadow_offset = 5
        shadow_rect = pygame.Rect(self.modal_x + shadow_offset, self.modal_y + shadow_offset, 
                                self.modal_width, self.modal_height)
        shadow_surface = pygame.Surface((shadow_rect.width, shadow_rect.height))
        shadow_surface.set_alpha(50)
        shadow_surface.fill(BLACK)
        screen.blit(shadow_surface, shadow_rect)
        
        # Title with Earth theme
        title_text = self.font_title.render("GAME CONTROLS", True, DARK_GREEN)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, self.modal_y + 60))
        
        # Title background with Earth theme
        title_bg_rect = pygame.Rect(title_rect.x - 20, title_rect.y - 10, 
                                   title_rect.width + 40, title_rect.height + 20)
        pygame.draw.rect(screen, BROWN, title_bg_rect, border_radius=10)
        screen.blit(title_text, title_rect)
        
        # Controls sections with proper spacing
        y_offset = self.modal_y + self.padding + 60  # Start after title
        
        # Movement & Aiming Section
        self.draw_section(screen, "MOVEMENT & AIMING", [
            "↑/↓ or W/S - Adjust Angle",
            "←/→ or A/D - Adjust Power"
        ], y_offset)
        
        # Bullet Selection Section
        y_offset += self.line_spacing * 3 + self.category_spacing
        self.draw_section(screen, "BULLET SELECTION", [
            "Q/E - Cycle Bullet Types",
            "1-8 - Select Specific Bullet"
        ], y_offset)
        
        # Game Actions Section
        y_offset += self.line_spacing * 3 + self.category_spacing
        self.draw_section(screen, "GAME ACTIONS", [
            "SPACE - Fire Projectile",
            "R - Reset Game",
            "H - Toggle This Help",
            "ESC - Quit Game"
        ], y_offset)
        
        # Close button with Earth theme styling
        button_x = (self.screen_width - self.button_width) // 2
        button_y = self.modal_y + self.modal_height - self.padding - 20
        
        button_rect = pygame.Rect(button_x, button_y, self.button_width, self.button_height)
        
        # Check if mouse is over button
        mouse_pos = pygame.mouse.get_pos()
        is_hovered = button_rect.collidepoint(mouse_pos)
        
        # Button styling with Earth theme
        button_color = GREEN if is_hovered else WHITE
        pygame.draw.rect(screen, button_color, button_rect, border_radius=12)
        pygame.draw.rect(screen, BROWN, button_rect, border_radius=12, width=3)
        
        # Button text
        button_text = self.font_button.render("CLOSE", True, BLACK)
        button_text_rect = button_text.get_rect(center=button_rect.center)
        screen.blit(button_text, button_text_rect)
        
        return button_rect
    
    def draw_section(self, screen, category_title, controls, y_offset):
        """Draw a section with category and controls"""
        # Category title
        category_text = self.font_category.render(category_title, True, BLUE)
        category_rect = category_text.get_rect(x=self.modal_x + self.padding, y=y_offset)
        screen.blit(category_text, category_rect)
        
        # Controls with indentation
        control_y = y_offset + self.line_spacing
        for control in controls:
            # Add indentation for controls
            control_text = self.font_controls.render(f"  {control}", True, BLACK)
            control_rect = control_text.get_rect(x=self.modal_x + self.padding, y=control_y)
            screen.blit(control_text, control_rect)
            control_y += self.line_spacing
    
    def handle_click(self, pos, button_rect):
        """Handle mouse clicks on the modal"""
        return button_rect.collidepoint(pos)

import pygame

# Earth Theme Colors (matching other modals)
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

class ExitModal:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.font_title = pygame.font.Font(None, 56)
        self.font_message = pygame.font.Font(None, 32)
        self.font_button = pygame.font.Font(None, 24)
        
        # Modal dimensions
        self.modal_width = 400
        self.modal_height = 300
        self.modal_x = (screen_width - self.modal_width) // 2
        self.modal_y = (screen_height - self.modal_height) // 2
        
        # Content padding
        self.padding = 40
        self.button_width = 120
        self.button_height = 45
        self.button_spacing = 20
        
    def draw(self, screen):
        """Draw exit confirmation modal with Earth theme"""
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
        title_text = self.font_title.render("EXIT GAME", True, DARK_GREEN)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, self.modal_y + 60))
        
        # Title background with Earth theme
        title_bg_rect = pygame.Rect(title_rect.x - 20, title_rect.y - 10, 
                                   title_rect.width + 40, title_rect.height + 20)
        pygame.draw.rect(screen, BROWN, title_bg_rect, border_radius=10)
        screen.blit(title_text, title_rect)
        
        # Message text
        message_text = self.font_message.render("Are you sure you want to quit?", True, BLACK)
        message_rect = message_text.get_rect(center=(self.screen_width // 2, self.modal_y + 130))
        screen.blit(message_text, message_rect)
        
        # Buttons (Yes and No)
        button_y = self.modal_y + self.modal_height - self.padding - 20
        
        # Yes button
        yes_button_x = (self.screen_width // 2) - self.button_width - (self.button_spacing // 2)
        yes_button_rect = pygame.Rect(yes_button_x, button_y, self.button_width, self.button_height)
        
        # Check if mouse is over Yes button
        mouse_pos = pygame.mouse.get_pos()
        yes_is_hovered = yes_button_rect.collidepoint(mouse_pos)
        
        # Yes button styling
        yes_button_color = RED if yes_is_hovered else WHITE
        pygame.draw.rect(screen, yes_button_color, yes_button_rect, border_radius=12)
        pygame.draw.rect(screen, DARK_GRAY, yes_button_rect, border_radius=12, width=3)
        
        # Yes button text
        yes_button_text = self.font_button.render("YES", True, BLACK)
        yes_button_text_rect = yes_button_text.get_rect(center=yes_button_rect.center)
        screen.blit(yes_button_text, yes_button_text_rect)
        
        # No button
        no_button_x = (self.screen_width // 2) + (self.button_spacing // 2)
        no_button_rect = pygame.Rect(no_button_x, button_y, self.button_width, self.button_height)
        
        # Check if mouse is over No button
        no_is_hovered = no_button_rect.collidepoint(mouse_pos)
        
        # No button styling
        no_button_color = GREEN if no_is_hovered else WHITE
        pygame.draw.rect(screen, no_button_color, no_button_rect, border_radius=12)
        pygame.draw.rect(screen, BROWN, no_button_rect, border_radius=12, width=3)
        
        # No button text
        no_button_text = self.font_button.render("NO", True, BLACK)
        no_button_text_rect = no_button_text.get_rect(center=no_button_rect.center)
        screen.blit(no_button_text, no_button_text_rect)
        
        return yes_button_rect, no_button_rect
    
    def handle_click(self, pos, yes_button_rect, no_button_rect):
        """Handle mouse clicks on the modal"""
        if yes_button_rect.collidepoint(pos):
            return "yes"
        elif no_button_rect.collidepoint(pos):
            return "no"
        return None

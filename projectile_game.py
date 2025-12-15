import pygame
import math
import random
from splash_screen import SplashScreen
from game_over_modal import GameOverModal
from controls_modal import ControlsModal
from bullets_modal import BulletsModal
from exit_modal import ExitModal
from how_to_play_modal import HowToPlayModal
from constants import *
from bullet_types import BULLET_TYPES, BULLET_TYPE_KEYS
from projectile import Projectile
from cannon import Cannon
from target import Target

# Initialize Pygame
pygame.init()

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Physics Projectile Game")
        self.clock = pygame.time.Clock()
        
        # Fonts
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        
        # Preload bullet images
        self.bullet_images = {}
        self.load_bullet_images()
        
        # Game objects
        self.cannon = Cannon(100, SCREEN_HEIGHT - GROUND_HEIGHT - 20)
        self.projectile = None
        self.target = Target(SCREEN_WIDTH - 200, SCREEN_HEIGHT - GROUND_HEIGHT - 150, 35)
        self.wind = 0  # Wind force (can be adjusted)
        
        # Lives system
        self.lives = 3
        self.max_lives = 3
        
        # Statistics tracking
        self.score = 0
        self.total_shots = 0
        self.total_hits = 0
        
        # UI elements
        self.game_over_modal = GameOverModal(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.controls_modal = ControlsModal(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.bullets_modal = BulletsModal(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.exit_modal = ExitModal(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.how_to_play_modal = HowToPlayModal(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.show_game_over = False
        self.show_controls = False
        self.show_bullets = False
        self.show_exit = False
        self.show_how_to_play = False
        self.came_from_splash = False  # Track if we came from splash screen
        
    def load_bullet_images(self):
        """Preload all bullet images for better performance"""
        bullet_image_map = {
            'human': 'human.png',
            'basketball': 'basketball.png',
            'cannonball': 'cannonball.png',
            'feather': 'feather.png',
            'ironball': 'ironball.png',
            'rock': 'rock.png',
            'tires': 'tire.png'
        }
        
        import os
        for bullet_type, filename in bullet_image_map.items():
            try:
                # Try relative path first
                image_path = f'assets/bullets/{filename}'
                if not os.path.exists(image_path):
                    # Try absolute path
                    current_dir = os.path.dirname(os.path.abspath(__file__))
                    image_path = os.path.join(current_dir, image_path)
                
                if os.path.exists(image_path):
                    image = pygame.image.load(image_path).convert_alpha()
                    # Scale to appropriate size for indicator
                    image = pygame.transform.scale(image, (30, 30))
                    self.bullet_images[bullet_type] = image
                    print(f"Loaded bullet image: {bullet_type} -> {image_path}")
                else:
                    print(f"Bullet image not found: {image_path}")
            except Exception as e:
                print(f"Failed to load {bullet_type} image: {e}")
    
    def handle_input(self):
        keys = pygame.key.get_pressed()
        
        # Angle adjustment
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.cannon.adjust_angle(0.5)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.cannon.adjust_angle(-0.5)
        
        # Power adjustment
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.cannon.adjust_power(0.5)
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.cannon.adjust_power(-0.5)
        
        # Fire projectile (only when no modals are shown)
        if keys[pygame.K_SPACE] and not (self.show_game_over or self.show_controls or self.show_bullets or self.show_exit):
            if self.projectile is None or not self.projectile.active:
                self.projectile = self.cannon.fire()
                self.total_shots += 1
    
    def update(self):
        if self.projectile and self.projectile.active:
            self.projectile.update(self.wind)
            
            # Check collision with target
            if self.target.check_collision(self.projectile):
                self.projectile.active = False
                self.total_hits += 1
                self.score += 100  # Add points for hit
                # Create new target after a hit
                pygame.time.wait(500)
                self.target = Target(
                    random.randint(SCREEN_WIDTH // 2, SCREEN_WIDTH - 100),
                    random.randint(100, SCREEN_HEIGHT - GROUND_HEIGHT - 200),
                    35
                )
                self.projectile = None
            elif self.projectile.y >= SCREEN_HEIGHT - GROUND_HEIGHT:
                # Projectile hit ground - lose a life
                self.projectile.active = False
                self.lives -= 1
                if self.lives <= 0:
                    self.show_game_over = True
                self.projectile = None
            elif not self.projectile.active:
                # Projectile went off screen without hitting target or ground - lose a life
                self.lives -= 1
                if self.lives <= 0:
                    self.show_game_over = True
                self.projectile = None
    
    def draw_background(self):
        # Sky
        self.screen.fill(SKY_BLUE)
        
        # Ground
        ground_rect = pygame.Rect(0, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH, GROUND_HEIGHT)
        pygame.draw.rect(self.screen, GREEN, ground_rect)
        
        # Ground details
        for i in range(0, SCREEN_WIDTH, 50):
            pygame.draw.line(self.screen, (0, 100, 0), 
                           (i, SCREEN_HEIGHT - GROUND_HEIGHT),
                           (i + 25, SCREEN_HEIGHT - GROUND_HEIGHT - 5), 2)
    
    def draw_heart(self, x, y, size, color):
        """Draw a heart shape"""
        # Heart shape using circles and polygon
        # Left circle
        pygame.draw.circle(self.screen, color, (x, y), size // 2)
        # Right circle
        pygame.draw.circle(self.screen, color, (x + size // 2, y), size // 2)
        # Bottom triangle
        points = [
            (x - size // 2, y),
            (x + size, y),
            (x + size // 2, y + size)
        ]
        pygame.draw.polygon(self.screen, color, points)
    
    def draw_bullet_indicator(self):
        """Draw bullet indicator above cannon showing current bullet type with actual image"""
        try:
            bullet_data = BULLET_TYPES[self.cannon.selected_bullet_type]
            bullet_name = bullet_data['name']
            bullet_color = bullet_data['color']
            bullet_radius = bullet_data.get('radius', 8)
        except Exception as e:
            bullet_name = "Human"
            bullet_color = (100, 100, 100)
            bullet_radius = 8
        
        # Position indicator above cannon with more spacing
        cannon_x = self.cannon.x
        cannon_y = self.cannon.y
        
        # Indicator background
        indicator_width = 200
        indicator_height = 40
        indicator_x = cannon_x - indicator_width // 2
        indicator_y = 300  # Fixed Y position as requested
        
        # Draw background box
        indicator_rect = pygame.Rect(indicator_x, indicator_y, indicator_width, indicator_height)
        pygame.draw.rect(self.screen, WHITE, indicator_rect, border_radius=8)
        pygame.draw.rect(self.screen, BLACK, indicator_rect, border_radius=8, width=2)
        
        # Load and draw actual bullet image
        bullet_display_x = indicator_x + 20
        bullet_display_y = indicator_y + indicator_height // 2
        
        # Map bullet types to image files
        bullet_image_map = {
            'human': 'human.png',
            'basketball': 'basketball.png',
            'cannonball': 'cannonball.png',
            'feather': 'feather.png',
            'ironball': 'ironball.png',
            'rock': 'rock.png',
            'tires': 'tire.png'
        }
        try:
            bullet_image = self.bullet_images.get(self.cannon.selected_bullet_type)
            if bullet_image:
                # Draw bullet image with proper positioning
                image_rect = bullet_image.get_rect()
                image_rect.center = (bullet_display_x, bullet_display_y)
                self.screen.blit(bullet_image, image_rect)
            # Remove the fallback circle - if no image, show nothing instead of a dot
                
        except Exception as e:
            # Don't show fallback circle on error - just skip drawing the image
            pass
        
        # Draw bullet name
        name_text = self.small_font.render(bullet_name, True, BLACK)
        name_rect = name_text.get_rect()
        name_rect.left = bullet_display_x + 20  # Adjusted for image size
        name_rect.centery = bullet_display_y
        self.screen.blit(name_text, name_rect)
    
    def draw_ui(self):
        # Draw hearts (lives) - centered at top with gaps
        heart_size = 30
        heart_gap = 20  # Gap between hearts
        total_hearts_width = self.max_lives * heart_size + (self.max_lives - 1) * heart_gap
        start_x = (SCREEN_WIDTH - total_hearts_width) // 2
        heart_y = 20
        
        for i in range(self.max_lives):
            heart_x = start_x + i * (heart_size + heart_gap)
            if i < self.lives:
                # Draw filled heart (red)
                self.draw_heart(heart_x, heart_y, heart_size, RED)
            else:
                # Draw empty heart (gray)
                self.draw_heart(heart_x, heart_y, heart_size, DARK_GRAY)
        
        # Draw score - positioned at top-right
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        score_rect = score_text.get_rect()
        score_rect.topright = (SCREEN_WIDTH - 20, 20)
        self.screen.blit(score_text, score_rect)
        
        # Draw bullets hint text - positioned to the left with more spacing
        bullets_hint_text = self.small_font.render("Press B for Bullets", True, BLACK)
        bullets_hint_rect = bullets_hint_text.get_rect()
        bullets_hint_rect.bottomright = (SCREEN_WIDTH - 250, SCREEN_HEIGHT - 20)  # Moved further left
        self.screen.blit(bullets_hint_text, bullets_hint_rect)
        
        # Draw hint text - positioned in bottom-right corner with more spacing
        hint_text = self.small_font.render("Press H for Controls", True, BLACK)
        hint_rect = hint_text.get_rect()
        hint_rect.bottomright = (SCREEN_WIDTH - 50, SCREEN_HEIGHT - 20)  # Kept at edge
        self.screen.blit(hint_text, hint_rect)
        
                
        # Draw angle and power info - left side, below hearts
        angle_text = self.small_font.render(f"Angle: {self.cannon.angle:.1f}°", True, BLACK)
        power_text = self.small_font.render(f"Power: {self.cannon.power:.1f}", True, BLACK)
        wind_text = self.small_font.render(f"Wind: {self.wind:.2f}", True, BLACK)
        shots_text = self.small_font.render(f"Shots: {self.total_shots}", True, BLACK)
        hits_text = self.small_font.render(f"Hits: {self.total_hits}", True, BLACK)
        accuracy = (self.total_hits / self.total_shots * 100) if self.total_shots > 0 else 0
        accuracy_text = self.small_font.render(f"Accuracy: {accuracy:.1f}%", True, BLACK)
        
        # Bullet type info
        try:
            bullet_data = BULLET_TYPES[self.cannon.selected_bullet_type]
            bullet_name_text = self.small_font.render(f"Bullet: {bullet_data['name']}", True, BLACK)
            bullet_weight_text = self.small_font.render(f"Weight: {bullet_data['weight']:.1f}x", True, BLACK)
        except Exception as e:
            # Fallback if there's an issue with bullet data
            bullet_name_text = self.small_font.render("Bullet: Human", True, BLACK)
            bullet_weight_text = self.small_font.render("Weight: 1.0x", True, BLACK)
        
        # Position UI elements on left side, starting below hearts
        left_ui_y = 70  # Start below the hearts
        left_ui_x = 20
        
        if angle_text:
            self.screen.blit(angle_text, (left_ui_x, left_ui_y))
        if power_text:
            self.screen.blit(power_text, (left_ui_x, left_ui_y + 25))
        if wind_text:
            self.screen.blit(wind_text, (left_ui_x, left_ui_y + 50))
        if bullet_name_text:
            self.screen.blit(bullet_name_text, (left_ui_x, left_ui_y + 75))
        if bullet_weight_text:
            self.screen.blit(bullet_weight_text, (left_ui_x, left_ui_y + 100))
        if shots_text:
            self.screen.blit(shots_text, (left_ui_x, left_ui_y + 125))
        if hits_text:
            self.screen.blit(hits_text, (left_ui_x, left_ui_y + 150))
        if accuracy_text:
            self.screen.blit(accuracy_text, (left_ui_x, left_ui_y + 175))
    
    def draw(self):
        self.draw_background()
        
        # Draw trajectory preview (optional - shows where the shot will go)
        if self.projectile is None or not self.projectile.active:
            preview_points = []
            # Calculate starting position at end of barrel
            rads = math.radians(self.cannon.angle)
            start_x = self.cannon.x + math.cos(rads) * self.cannon.barrel_length
            start_y = self.cannon.y - math.sin(rads) * self.cannon.barrel_length
            temp_proj = Projectile(start_x, start_y, self.cannon.power, self.cannon.angle, 
                                  self.cannon.selected_bullet_type)
            
            for _ in range(300):  # Preview 300 frames ahead
                temp_proj.update(self.wind)
                if temp_proj.y > SCREEN_HEIGHT - GROUND_HEIGHT or not temp_proj.active:
                    break
                preview_points.append((int(temp_proj.x), int(temp_proj.y)))
            
            # Draw preview trajectory (commented out to remove dots)
            # for point in preview_points[::5]:  # Draw every 5th point for performance
            #     if 0 <= point[0] <= SCREEN_WIDTH and 0 <= point[1] <= SCREEN_HEIGHT:
            #         pygame.draw.circle(self.screen, (200, 200, 200, 100), point, 2)
        
        # Draw target
        self.target.draw(self.screen)
        
        # Draw bullet indicator above cannon
        self.draw_bullet_indicator()
        
        # Draw cannon
        self.cannon.draw(self.screen)
        
        # Draw projectile
        if self.projectile:
            self.projectile.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
    
    def run(self):
        """Main game loop with splash screen"""
        # Create splash screen
        splash = SplashScreen(SCREEN_WIDTH, SCREEN_HEIGHT)
        in_splash = True
        
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif in_splash:
                    # Handle splash screen events
                    splash_result = splash.handle_event(event)
                    if splash_result == True:
                        in_splash = False  # Start the game
                    elif splash_result == "exit":
                        self.show_exit = True
                        self.came_from_splash = True
                        in_splash = False
                    elif splash_result == "how_to_play":
                        self.show_how_to_play = True
                        in_splash = False  # Exit splash screen to show modal
                elif self.show_how_to_play:
                    # Handle how to play modal events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            self.show_how_to_play = False
                            in_splash = True  # Return to splash screen
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Check if close button was clicked
                        button_rect = self.how_to_play_modal.draw(self.screen)
                        if self.how_to_play_modal.handle_click(event.pos, button_rect):
                            self.show_how_to_play = False
                            in_splash = True  # Return to splash screen
                elif self.show_game_over:
                    # Handle game over modal events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_SPACE:
                            # Restart game
                            self.reset_game()
                            self.show_game_over = False
                        elif event.key == pygame.K_ESCAPE:
                            # Show exit modal instead of quitting
                            self.show_exit = True
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Check if restart button was clicked
                        button_rect = self.game_over_modal.draw(self.screen, 0, 0, 0, 0)  # Get button rect
                        if self.game_over_modal.handle_click(event.pos, button_rect):
                            self.reset_game()
                            self.show_game_over = False
                elif self.show_controls:
                    # Handle controls modal events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_h:
                            self.show_controls = False
                        elif event.key == pygame.K_ESCAPE:
                            # Show exit modal instead of closing
                            self.show_exit = True
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Check if close button was clicked
                        button_rect = self.controls_modal.draw(self.screen)  # Get button rect
                        if self.controls_modal.handle_click(event.pos, button_rect):
                            self.show_controls = False
                elif self.show_bullets:
                    # Handle bullets modal events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_b:
                            self.show_bullets = False
                        elif event.key == pygame.K_ESCAPE:
                            # Show exit modal instead of closing
                            self.show_exit = True
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Check if close button was clicked
                        button_rect = self.bullets_modal.draw(self.screen, BULLET_TYPES)  # Get button rect
                        if self.bullets_modal.handle_click(event.pos, button_rect):
                            self.show_bullets = False
                elif self.show_exit:
                    # Handle exit modal events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            self.show_exit = False
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        # Check if yes/no buttons were clicked
                        yes_button_rect, no_button_rect = self.exit_modal.draw(self.screen)
                        result = self.exit_modal.handle_click(event.pos, yes_button_rect, no_button_rect)
                        if result == "yes":
                            running = False
                        elif result == "no":
                            self.show_exit = False
                            if self.came_from_splash:
                                # Return to splash screen instead of going to game
                                in_splash = True
                                self.came_from_splash = False
                else:
                    # Handle game events
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_ESCAPE:
                            # Show exit modal instead of quitting directly
                            self.show_exit = True
                        elif event.key == pygame.K_r:
                            # Reset game
                            self.reset_game()
                        elif event.key == pygame.K_h:
                            # Toggle controls modal
                            self.show_controls = True
                        elif event.key == pygame.K_b:
                            # Toggle bullets modal
                            self.show_bullets = True
                        elif event.key == pygame.K_q:
                            self.cannon.cycle_bullet_type(-1)
                        elif event.key == pygame.K_e:
                            self.cannon.cycle_bullet_type(1)
                        elif event.key == pygame.K_1:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[0] if len(BULLET_TYPE_KEYS) > 0 else 'human')
                        elif event.key == pygame.K_2:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[1] if len(BULLET_TYPE_KEYS) > 1 else 'human')
                        elif event.key == pygame.K_3:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[2] if len(BULLET_TYPE_KEYS) > 2 else 'human')
                        elif event.key == pygame.K_4:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[3] if len(BULLET_TYPE_KEYS) > 3 else 'human')
                        elif event.key == pygame.K_5:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[4] if len(BULLET_TYPE_KEYS) > 4 else 'human')
                        elif event.key == pygame.K_6:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[5] if len(BULLET_TYPE_KEYS) > 5 else 'human')
                        elif event.key == pygame.K_7:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[6] if len(BULLET_TYPE_KEYS) > 6 else 'human')
                        elif event.key == pygame.K_8:
                            self.cannon.select_bullet_type(BULLET_TYPE_KEYS[7] if len(BULLET_TYPE_KEYS) > 7 else 'human')
            
            if in_splash:
                # Update splash screen animation
                splash.update_animation()
                # Draw splash screen
                splash.draw(self.screen)
            elif self.show_how_to_play:
                # Draw splash screen first, then how to play modal on top
                splash.update_animation()
                splash.draw(self.screen)
                button_rect = self.how_to_play_modal.draw(self.screen)
            elif self.show_game_over:
                # Draw game over modal
                self.draw_background()
                button_rect = self.game_over_modal.draw(
                    self.screen, 
                    (self.total_hits / self.total_shots * 100) if self.total_shots > 0 else 0,
                    self.score,
                    self.total_shots,
                    self.total_hits
                )
            elif self.show_controls:
                # Draw controls modal
                self.draw_background()
                self.controls_modal.draw(self.screen)
            elif self.show_bullets:
                # Draw bullets modal
                self.draw_background()
                self.bullets_modal.draw(self.screen, BULLET_TYPES)
            elif self.show_exit:
                # Draw exit modal
                self.draw_background()
                self.exit_modal.draw(self.screen)
            else:
                # Run game logic
                self.handle_input()
                self.update()
                self.draw()
            
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
    
    def reset_game(self):
        """Reset game to initial state"""
        self.lives = 3
        self.score = 0
        self.total_shots = 0
        self.total_hits = 0
        self.projectile = None
        self.target = Target(
            random.randint(SCREEN_WIDTH // 2, SCREEN_WIDTH - 100),
            random.randint(100, SCREEN_HEIGHT - GROUND_HEIGHT - 200),
            35
        )
        # Clear any pending key states to prevent immediate firing
        pygame.event.clear()
        # Add a small delay to ensure key states are cleared
        pygame.time.wait(100)

if __name__ == "__main__":
    game = Game()
    game.run()


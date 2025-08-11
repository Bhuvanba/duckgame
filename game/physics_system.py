import pygame
import random

class PhysicsObject:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.gravity = 0.8
        self.jump_strength = -15
        self.max_fall_speed = 12
        self.friction = 0.8
        
    def apply_gravity(self):
        if not self.on_ground:
            self.vel_y += self.gravity
            if self.vel_y > self.max_fall_speed:
                self.vel_y = self.max_fall_speed
    
    def apply_friction(self):
        self.vel_x *= self.friction
    
    def jump(self):
        if self.on_ground:
            self.vel_y = self.jump_strength
            self.on_ground = False
    
    def move(self, dx):
        self.vel_x += dx
        # Limit horizontal speed
        max_speed = 8
        if self.vel_x > max_speed:
            self.vel_x = max_speed
        elif self.vel_x < -max_speed:
            self.vel_x = -max_speed
    
    def update_position(self, platforms):
        # Apply physics
        self.apply_gravity()
        self.apply_friction()
        
        # Update horizontal position
        self.x += self.vel_x
        
        # Check horizontal collisions
        self.check_horizontal_collisions(platforms)
        
        # Update vertical position
        self.y += self.vel_y
        
        # Check vertical collisions
        self.check_vertical_collisions(platforms)
    
    def check_horizontal_collisions(self, platforms):
        player_rect = self.get_rect()
        
        for platform in platforms:
            if player_rect.colliderect(platform.rect):  # Use platform.rect
                if self.vel_x > 0:  # Moving right
                    self.x = platform.rect.left - self.width  # Use platform.rect.left
                elif self.vel_x < 0:  # Moving left
                    self.x = platform.rect.right  # Use platform.rect.right
                self.vel_x = 0
    
    def check_vertical_collisions(self, platforms):
        player_rect = self.get_rect()
        
        for platform in platforms:
            if player_rect.colliderect(platform.rect):  # Use platform.rect
                if self.vel_y > 0:  # Falling
                    self.y = platform.rect.top - self.height  # Use platform.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                elif self.vel_y < 0:  # Jumping
                    self.y = platform.rect.bottom  # Use platform.rect.bottom
                    self.vel_y = 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Platform:
    def __init__(self, x, y, width, height, platform_type="normal"):
        self.rect = pygame.Rect(x, y, width, height)
        self.platform_type = platform_type
        self.color = self.get_color()
        self.sprite = self.create_detailed_sprite()
    
    def get_color(self):
        colors = {
            "normal": (139, 69, 19),  # Brown
            "grass": (34, 139, 34),   # Forest green
            "dirt": (101, 67, 33),    # Dark brown
            "stone": (105, 105, 105), # Dim gray
            "ice": (176, 224, 230),   # Powder blue
            "lava": (255, 69, 0)      # Red orange
        }
        return colors.get(self.platform_type, (139, 69, 19))
    
    def create_detailed_sprite(self):
        """Create detailed sprite for platforms"""
        sprite = pygame.Surface((self.rect.width, self.rect.height))
        
        if self.platform_type == "grass":
            # Green grass block with texture
            sprite.fill((34, 139, 34))  # Base green
            
            # Add grass texture on top
            for i in range(0, self.rect.width, 4):
                grass_height = random.randint(2, 6)
                pygame.draw.rect(sprite, (0, 100, 0), (i, 0, 2, grass_height))
            
            # Add some dirt showing underneath
            pygame.draw.rect(sprite, (101, 67, 33), (0, self.rect.height - 8, self.rect.width, 8))
            
        elif self.platform_type == "dirt":
            # Brown dirt with texture
            sprite.fill((101, 67, 33))
            
            # Add some texture spots
            for _ in range(self.rect.width // 8):
                x = random.randint(0, self.rect.width - 4)
                y = random.randint(0, self.rect.height - 4)
                pygame.draw.circle(sprite, (80, 50, 20), (x, y), 2)
                
        else:
            sprite.fill(self.color)
        
        # Add border
        pygame.draw.rect(sprite, (0, 0, 0), sprite.get_rect(), 1)
        return sprite
    
    def draw(self, screen, camera=None):
        if camera:
            pos = camera.apply_rect(self.rect)
            screen.blit(self.sprite, pos)
        else:
            screen.blit(self.sprite, self.rect)
import pygame

class Camera:
    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.x = 0
        self.y = 0
        self.target_x = 0
        self.smoothing = 0.1
        
    def update(self, target):
        # Follow the player with some smoothing
        self.target_x = target.x - self.screen_width // 2
        self.x += (self.target_x - self.x) * self.smoothing
        
        # Keep camera within reasonable bounds
        self.x = max(0, self.x)
        
    def apply(self, rect):
        # Apply camera offset to any rect
        return pygame.Rect(rect.x - self.x, rect.y - self.y, rect.width, rect.height)
        
    def apply_pos(self, x, y):
        # Apply camera offset to position
        return (x - self.x, y - self.y)
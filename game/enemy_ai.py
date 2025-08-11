import pygame
import random
import math

class EnemyAI:
    def __init__(self, character):
        self.character = character
        self.state = "patrol"  # patrol, chase, attack, flee
        self.patrol_points = []
        self.current_target = 0
        self.detection_range = 100
        self.attack_range = 40
        self.patrol_speed = 0.5
        self.chase_speed = 1.0
        self.last_direction_change = 0
        self.direction = random.choice([-1, 1])
        
        # Set up patrol points
        self.setup_patrol()
    
    def setup_patrol(self):
        """Set up patrol points around the character's starting position"""
        start_x, start_y = self.character.x, self.character.y
        self.patrol_points = [
            (start_x - 50, start_y),
            (start_x + 50, start_y),
            (start_x, start_y - 30),
            (start_x, start_y + 30)
        ]
    
    def update(self, player, current_time):
        """Update AI behavior based on player position"""
        distance_to_player = self.get_distance_to_player(player)
        
        if distance_to_player < self.attack_range:
            self.state = "attack"
        elif distance_to_player < self.detection_range:
            self.state = "chase"
        elif self.character.health < self.character.max_health * 0.3:
            self.state = "flee"
        else:
            self.state = "patrol"
        
        if self.state == "patrol":
            self.patrol_behavior(current_time)
        elif self.state == "chase":
            self.chase_behavior(player)
        elif self.state == "flee":
            self.flee_behavior(player)
        elif self.state == "attack":
            self.attack_behavior(player)
    
    def get_distance_to_player(self, player):
        dx = self.character.x - player.x
        dy = self.character.y - player.y
        return math.sqrt(dx*dx + dy*dy)
    
    def patrol_behavior(self, current_time):
        """Simple back and forth patrol"""
        if current_time - self.last_direction_change > 3000:  # Change direction every 3 seconds
            self.direction *= -1
            self.last_direction_change = current_time
        
        self.character.x += self.direction * self.patrol_speed
    
    def chase_behavior(self, player):
        """Move towards the player"""
        dx = player.x - self.character.x
        dy = player.y - self.character.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance > 0:
            # Normalize and apply chase speed
            self.character.x += (dx / distance) * self.chase_speed
            self.character.y += (dy / distance) * self.chase_speed
    
    def flee_behavior(self, player):
        """Move away from the player"""
        dx = self.character.x - player.x
        dy = self.character.y - player.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance > 0:
            # Normalize and apply flee speed
            self.character.x += (dx / distance) * self.chase_speed
            self.character.y += (dy / distance) * self.chase_speed
    
    def attack_behavior(self, player):
        """Attack behavior - could trigger combat"""
        # This could trigger combat or deal damage
        pass
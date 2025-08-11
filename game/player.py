import pygame
from physics_system import PhysicsObject
from inventory import Inventory
from abilities import SpecialAbility, Ability, AbilityType

class Duck(PhysicsObject):
    def __init__(self, x, y):
        super().__init__(x, y, 32, 32)
        self.max_health = 100
        self.health = self.max_health
        self.level = 1
        self.experience = 0
        self.experience_to_next_level = 100
        
        # Game progress
        self.keys = []
        self.companions = []
        self.current_level = 1
        self.current_biome = "grassland"
        
        # Combat stats
        self.attack_power = 15
        self.defense = 8
        self.magic_power = 10
        self.mana = 50
        self.max_mana = 50
        
        # Inventory and abilities
        self.inventory = Inventory()
        self.abilities = self.initialize_abilities()
        
        # Sprite
        self.sprite = self.create_sprite()
        
        # Movement
        self.move_speed = 1.2
    
    def handle_input(self, keys_pressed):
        # Horizontal movement
        if pygame.K_LEFT in keys_pressed or pygame.K_a in keys_pressed:
            self.move(-self.move_speed)
        if pygame.K_RIGHT in keys_pressed or pygame.K_d in keys_pressed:
            self.move(self.move_speed)
        
        # Jumping
        if pygame.K_SPACE in keys_pressed or pygame.K_UP in keys_pressed or pygame.K_w in keys_pressed:
            self.jump()
    
    def initialize_abilities(self):
        """Initialize abilities system"""
        return {
            SpecialAbility.DASH: {
                "name": "Quick Dash",
                "description": "Dash forward quickly",
                "unlocked": False,
                "unlock_level": 5,
                "mana_cost": 10
            },
            SpecialAbility.HEAL: {
                "name": "Self Heal",
                "description": "Restore health",
                "unlocked": False,
                "unlock_level": 10,
                "mana_cost": 15
            },
            SpecialAbility.SHIELD: {
                "name": "Magic Shield",
                "description": "Temporary defense boost",
                "unlocked": False,
                "unlock_level": 15,
                "mana_cost": 20
            },
            SpecialAbility.FLIGHT: {
                "name": "Brief Flight",
                "description": "Fly for a short time",
                "unlocked": False,
                "unlock_level": 20,
                "mana_cost": 25
            },
            SpecialAbility.STEALTH: {
                "name": "Stealth Mode",
                "description": "Become invisible briefly",
                "unlocked": False,
                "unlock_level": 25,
                "mana_cost": 30
            }
        }
    
    def use_ability(self, ability_type):
        """Use a special ability"""
        if ability_type in self.abilities:
            ability_data = self.abilities[ability_type]
            if ability_data["unlocked"] and self.mana >= ability_data["mana_cost"]:
                self.mana -= ability_data["mana_cost"]
                print(f"Used {ability_data['name']}!")
                return True
        return False
    
    def gain_experience(self, amount):
        """Gain experience and level up"""
        self.experience += amount
        while self.experience >= self.experience_to_next_level:
            self.level_up()
    
    def level_up(self):
        """Level up and unlock abilities"""
        self.experience -= self.experience_to_next_level
        self.level += 1
        self.experience_to_next_level = int(self.experience_to_next_level * 1.2)
        
        # Unlock abilities based on level
        for ability_type, ability_data in self.abilities.items():
            if self.level >= ability_data["unlock_level"] and not ability_data["unlocked"]:
                ability_data["unlocked"] = True
                print(f"Ability unlocked: {ability_data['name']}!")
    
    def add_key(self, key_data):
        self.keys.append(key_data)
        print(f"Key obtained: {key_data['name']}!")
    
    def use_key(self, door):
        """Try to use a key on a door"""
        for key in self.keys:
            if key.get('door_type') == door.door_type or key.get('universal', False):
                self.keys.remove(key)
                print(f"Used key: {key['name']}!")
                return True
        print("No matching key found!")
        return False
    
    def create_sprite(self):
        sprite = pygame.Surface((self.width, self.height), pygame.SRCALPHA)
        
        # Duck body (yellow oval)
        pygame.draw.ellipse(sprite, (255, 215, 0), (5, 10, 22, 18))
        
        # Duck head (smaller yellow circle)
        pygame.draw.circle(sprite, (255, 215, 0), (16, 8), 8)
        
        # Duck beak (orange triangle)
        beak_points = [(24, 8), (30, 6), (30, 10)]
        pygame.draw.polygon(sprite, (255, 140, 0), beak_points)
        
        # Duck eye (black dot with white highlight)
        pygame.draw.circle(sprite, (0, 0, 0), (18, 6), 2)
        pygame.draw.circle(sprite, (255, 255, 255), (19, 5), 1)
        
        # Duck feet (orange)
        pygame.draw.ellipse(sprite, (255, 140, 0), (8, 26, 6, 4))
        pygame.draw.ellipse(sprite, (255, 140, 0), (18, 26, 6, 4))
        
        # Duck wing (darker yellow)
        pygame.draw.ellipse(sprite, (255, 193, 37), (10, 12, 12, 8))
        
        return sprite
    
    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))
        
        # Draw health bar
        health_bar_width = 40
        health_bar_height = 6
        health_percentage = self.health / self.max_health
        
        # Background (red)
        pygame.draw.rect(screen, (255, 0, 0), 
                        (self.x, self.y - 10, health_bar_width, health_bar_height))
        # Health (green)
        pygame.draw.rect(screen, (0, 255, 0), 
                        (self.x, self.y - 10, health_bar_width * health_percentage, health_bar_height))
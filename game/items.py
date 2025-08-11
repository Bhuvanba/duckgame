import pygame
from characters import Biome

class Key:
    def __init__(self, name, x, y, level_id):
        self.name = name
        self.x = x
        self.y = y
        self.width = 16
        self.height = 16
        self.level_id = level_id
        
        # Create key sprite
        self.sprite = pygame.Surface((self.width, self.height))
        self.sprite.fill((255, 215, 0))  # Gold color
    
    def can_unlock(self, door):
        return self.level_id == door.required_level
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))

class Door:
    def __init__(self, x, y, leads_to_level):
        self.x = x
        self.y = y
        self.width = 32
        self.height = 48
        self.leads_to_level = leads_to_level
        self.required_level = leads_to_level - 1
        
        # Create door sprite
        self.sprite = pygame.Surface((self.width, self.height))
        self.sprite.fill((139, 69, 19))  # Saddle brown
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))
        
        # Draw level number on door
        font = pygame.font.Font(None, 24)
        level_text = font.render(str(self.leads_to_level), True, (255, 255, 255))
        text_rect = level_text.get_rect(center=(self.x + self.width//2, self.y + self.height//2))
        screen.blit(level_text, text_rect)

class BiomeItem:
    def __init__(self, name, x, y, biome):
        self.name = name
        self.x = x
        self.y = y
        self.width = 20
        self.height = 20
        self.biome = biome
        self.value = self.get_item_value()
        self.description = self.get_item_description()
        
        # Create item sprite based on biome
        self.sprite = self.create_sprite()
    
    def get_item_value(self):
        values = {
            "Healing Herb": 15,
            "Carrot": 5,
            "Water Pouch": 20,
            "Ice Shard": 25,
            "Fire Crystal": 30,
            "Wind Crystal": 25,
            "Mushrooms": 10,
            "Honey": 20
        }
        return values.get(self.name, 5)
    
    def get_item_description(self):
        descriptions = {
            "Healing Herb": "Restores health when consumed",
            "Carrot": "A crunchy snack that boosts energy",
            "Water Pouch": "Essential for desert survival",
            "Ice Shard": "Cold to the touch, useful in hot climates",
            "Fire Crystal": "Warm crystal that provides heat",
            "Wind Crystal": "Light crystal that enhances movement",
            "Mushrooms": "Forest fungi with mysterious properties",
            "Honey": "Sweet substance that slowly heals over time"
        }
        return descriptions.get(self.name, "A mysterious item")
    
    def create_sprite(self):
        sprite = pygame.Surface((self.width, self.height))
        
        # Color based on item type
        if "Crystal" in self.name:
            sprite.fill((0, 255, 255))  # Cyan for crystals
        elif "Herb" in self.name or "Mushrooms" in self.name:
            sprite.fill((0, 255, 0))    # Green for plants
        elif "Water" in self.name:
            sprite.fill((0, 0, 255))    # Blue for water
        elif "Fire" in self.name:
            sprite.fill((255, 0, 0))    # Red for fire items
        else:
            sprite.fill((255, 255, 0))  # Yellow for misc items
        
        return sprite
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def draw(self, screen):
        screen.blit(self.sprite, (self.x, self.y))

class ConsumableItem:
    def __init__(self, name, effect_type, effect_value):
        self.name = name
        self.effect_type = effect_type  # "heal", "mana", "buff"
        self.effect_value = effect_value
    
    def use(self, player):
        if self.effect_type == "heal":
            player.health = min(player.max_health, player.health + self.effect_value)
            return f"Restored {self.effect_value} health!"
        elif self.effect_type == "mana":
            player.mana = min(player.max_mana, player.mana + self.effect_value)
            return f"Restored {self.effect_value} mana!"
        elif self.effect_type == "buff":
            # Apply temporary buff
            return f"Applied {self.name} effect!"
        
        return "Item used!"

class Item:
    def __init__(self, name, item_type, value, description):
        self.name = name
        self.item_type = item_type  # "weapon", "armor", "consumable", "misc"
        self.value = value
        self.description = description
    
    def __str__(self):
        return f"{self.name}: {self.description}"
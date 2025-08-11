import pygame
import random
from characters import *

class Environment:
    def __init__(self, name, level_range, background_color, animals):
        self.name = name
        self.level_range = level_range
        self.background_color = background_color
        self.animals = animals
        self.special_features = []
        
    def get_random_animal(self, character_type):
        suitable_animals = [animal for animal in self.animals 
                          if animal["type"] == character_type]
        if suitable_animals:
            return random.choice(suitable_animals)
        return None

# Forest Environment (Levels 1-25)
class ForestEnvironment(Environment):
    def __init__(self):
        animals = [
            {"class": Rabbit, "type": CharacterType.FRIEND, "rarity": 0.4},
            {"class": Owl, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": Squirrel, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": Wolf, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": Bear, "type": CharacterType.ENEMY, "rarity": 0.2},
            {"class": WildBoar, "type": CharacterType.ENEMY, "rarity": 0.2}
        ]
        super().__init__("Forest", (1, 25), (34, 139, 34), animals)
        
# Desert Environment (Levels 26-50)
class DesertEnvironment(Environment):
    def __init__(self):
        animals = [
            {"class": Camel, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": Meerkat, "type": CharacterType.FRIEND, "rarity": 0.4},
            {"class": Snake, "type": CharacterType.ENEMY, "rarity": 0.4},
            {"class": Scorpion, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": Vulture, "type": CharacterType.ENEMY, "rarity": 0.2},
            {"class": Coyote, "type": CharacterType.ENEMY, "rarity": 0.2}
        ]
        super().__init__("Desert", (26, 50), (238, 203, 173), animals)
        
# Mountain Environment (Levels 51-75)
class MountainEnvironment(Environment):
    def __init__(self):
        animals = [
            {"class": Eagle, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": MountainGoat, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": Goat, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": MountainLion, "type": CharacterType.ENEMY, "rarity": 0.2},
            {"class": Yak, "type": CharacterType.ENEMY, "rarity": 0.2}
        ]
        super().__init__("Mountain", (51, 75), (139, 137, 137), animals)
        
# Swamp Environment (Levels 76-99)
class SwampEnvironment(Environment):
    def __init__(self):
        animals = [
            {"class": Frog, "type": CharacterType.FRIEND, "rarity": 0.4},
            {"class": Turtle, "type": CharacterType.FRIEND, "rarity": 0.3},
            {"class": Alligator, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": PoisonFrog, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": SwampRat, "type": CharacterType.ENEMY, "rarity": 0.2}
        ]
        super().__init__("Swamp", (76, 99), (85, 107, 47), animals)
        
# Underworld Environment (Levels 100+)
class UnderworldEnvironment(Environment):
    def __init__(self):
        animals = [
            {"class": PhoenixBird, "type": CharacterType.FRIEND, "rarity": 0.2},
            {"class": DragonBear, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": DemonWolf, "type": CharacterType.ENEMY, "rarity": 0.3},
            {"class": ShadowSnake, "type": CharacterType.ENEMY, "rarity": 0.3}
        ]
        super().__init__("Underworld", (100, 200), (139, 0, 0), animals)

def get_environment_for_level(level_number):
    if 1 <= level_number <= 25:
        return ForestEnvironment()
    elif 26 <= level_number <= 50:
        return DesertEnvironment()
    elif 51 <= level_number <= 75:
        return MountainEnvironment()
    elif 76 <= level_number <= 99:
        return SwampEnvironment()
    else:
        return UnderworldEnvironment()
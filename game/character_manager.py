import random
from characters import *
from environments import get_environment_for_level

class CharacterManager:
    def __init__(self):
        self.characters = {}
        
    def generate_characters_for_level(self, level_number):
        environment = get_environment_for_level(level_number)
        characters = []
        
        # Generate 2-5 characters per level
        num_characters = random.randint(2, 5)
        
        for i in range(num_characters):
            x = random.randint(100, 900)
            y = random.randint(100, 600)
            
            # 60% chance for enemy, 40% for friend
            if random.random() < 0.6:
                char_type = CharacterType.ENEMY
            else:
                char_type = CharacterType.FRIEND
                
            # Get appropriate animal for this environment
            animal_data = environment.get_random_animal(char_type)
            if animal_data:
                character = animal_data["class"](x, y)
                characters.append(character)
                
        self.characters[level_number] = characters
        return characters
        
    def get_characters_for_level(self, level_number):
        if level_number not in self.characters:
            return self.generate_characters_for_level(level_number)
        return self.characters[level_number]
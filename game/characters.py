import pygame
import random
from enum import Enum
from abilities import Ability, AbilityType

class CharacterType(Enum):
    FRIEND = "friend"
    ENEMY = "enemy"
    NEUTRAL = "neutral"
    BOSS = "boss"

class Biome(Enum):
    GRASSLAND = "grassland"
    FOREST = "forest"
    DESERT = "desert"
    MOUNTAIN = "mountain"
    SWAMP = "swamp"
    TUNDRA = "tundra"
    VOLCANO = "volcano"
    OCEAN = "ocean"
    CAVE = "cave"
    SKY = "sky"

class AnimalCharacter:
    def __init__(self, name, character_type, x, y, dialogue=None):
        self.name = name
        self.character_type = character_type
        self.x = x
        self.y = y
        self.width = 32
        self.height = 32
        self.dialogue = dialogue or []
        self.health = 50
        self.max_health = 50
        self.is_alive = True
        self.has_interacted = False
        
        # Combat stats
        self.attack_power = 10
        self.defense = 5
        self.special_abilities = []
        
        # Inventory
        self.inventory = {}
        
        # AI system for enemies
        if character_type == CharacterType.ENEMY or character_type == CharacterType.BOSS:
            from enemy_ai import EnemyAI
            self.ai = EnemyAI(self)
        else:
            self.ai = None
        
        # Create sprite based on character type
        self.sprite = self.create_sprite()
    
    def create_sprite(self):
        sprite = pygame.Surface((self.width, self.height))
        if self.character_type == CharacterType.FRIEND:
            sprite.fill((0, 255, 0))  # Green for friends
        elif self.character_type == CharacterType.ENEMY:
            sprite.fill((255, 0, 0))  # Red for enemies
        else:
            sprite.fill((128, 128, 128))  # Gray for neutral
        return sprite
    
    def create_detailed_sprite(self):
        sprite = pygame.Surface((self.width, self.height))
        sprite.fill((255, 255, 255))  # White background for transparency
        sprite.set_colorkey((255, 255, 255))  # Make white transparent
        
        # Draw based on character type and biome
        if self.character_type == CharacterType.ENEMY:
            if hasattr(self, 'biome') and self.biome == Biome.GRASSLAND:
                # Draw a detailed rabbit enemy
                pygame.draw.ellipse(sprite, (139, 69, 19), (5, 15, 20, 15))  # Body
                pygame.draw.ellipse(sprite, (139, 69, 19), (8, 5, 14, 12))   # Head
                pygame.draw.ellipse(sprite, (0, 0, 0), (12, 8, 2, 2))        # Eye
                pygame.draw.ellipse(sprite, (255, 192, 203), (10, 12, 3, 2)) # Nose
                # Ears
                pygame.draw.ellipse(sprite, (139, 69, 19), (6, 2, 4, 8))
                pygame.draw.ellipse(sprite, (139, 69, 19), (20, 2, 4, 8))
                # Legs
                pygame.draw.rect(sprite, (139, 69, 19), (8, 25, 3, 5))
                pygame.draw.rect(sprite, (139, 69, 19), (19, 25, 3, 5))
                
            elif hasattr(self, 'biome') and self.biome == Biome.FOREST:
                # Draw a detailed wolf enemy
                pygame.draw.ellipse(sprite, (64, 64, 64), (3, 12, 24, 18))   # Body
                pygame.draw.ellipse(sprite, (64, 64, 64), (20, 5, 15, 12))    # Head
                pygame.draw.ellipse(sprite, (255, 0, 0), (25, 8, 2, 2))       # Eye
                pygame.draw.polygon(sprite, (64, 64, 64), [(22, 5), (24, 2), (26, 5)]) # Ear
                pygame.draw.polygon(sprite, (64, 64, 64), [(30, 5), (32, 2), (34, 5)]) # Ear
                # Legs
                for x in [6, 12, 18, 24]:
                    pygame.draw.rect(sprite, (64, 64, 64), (x, 25, 3, 5))
                    
        return sprite
    
    def interact(self, player):
        if not self.has_interacted:
            self.has_interacted = True
            return self.dialogue
        return []
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def update(self, player):
        """Update character behavior"""
        if self.ai and self.is_alive:
            import pygame
            current_time = pygame.time.get_ticks()
            self.ai.update(player, current_time)
    
    def draw(self, screen, camera=None):
        if self.is_alive:
            if camera:
                pos = camera.apply_pos(self.x, self.y)
            else:
                pos = (self.x, self.y)
            
            # Use detailed sprite if available
            if hasattr(self, 'detailed_sprite'):
                screen.blit(self.detailed_sprite, pos)
            else:
                screen.blit(self.sprite, pos)

# Forest Animals
class Squirrel(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Chitter chitter! I know where the nuts... I mean keys are hidden!",
            "The forest paths can be tricky, let me guide you!",
            "I've seen many adventurers pass through here."
        ]
        super().__init__("Helpful Squirrel", CharacterType.FRIEND, x, y, dialogue)
        self.inventory = {"Acorn": 3, "Forest Map": 1}

class Bear(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "ROAR! This is MY forest!",
            "You smell like... duck. I don't like ducks!",
            "Prepare to become my lunch!"
        ]
        super().__init__("Angry Bear", CharacterType.ENEMY, x, y, dialogue)
        self.health = 120
        self.max_health = 120
        self.attack_power = 30
        self.special_abilities = ["Bear Hug", "Claw Swipe"]

class WildBoar(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Snort snort! Get out of my territory!",
            "I'll charge right through you!"
        ]
        super().__init__("Wild Boar", CharacterType.ENEMY, x, y, dialogue)
        self.health = 80
        self.max_health = 80
        self.attack_power = 25
        self.special_abilities = ["Charge Attack"]

# Desert Animals
class Camel(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "*Spits* Ah, another traveler in this harsh desert.",
            "I know the way to the oasis. Follow me, friend!",
            "The desert holds many secrets and dangers."
        ]
        super().__init__("Wise Camel", CharacterType.FRIEND, x, y, dialogue)
        self.inventory = {"Water": 5, "Desert Map": 1}
        self.special_abilities = ["Desert Navigation"]

class Meerkat(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Alert! Alert! Stranger approaching!",
            "Oh wait, you seem friendly. Welcome to our territory!",
            "We meerkats stick together. Want to join our watch?"
        ]
        super().__init__("Alert Meerkat", CharacterType.FRIEND, x, y, dialogue)
        self.special_abilities = ["Early Warning"]

class Scorpion(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "*Click click* Fresh meat in the desert...",
            "My sting is deadly, duck!"
        ]
        super().__init__("Desert Scorpion", CharacterType.ENEMY, x, y, dialogue)
        self.health = 60
        self.attack_power = 20
        self.special_abilities = ["Poison Sting"]

class Vulture(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Caw caw! I smell death approaching...",
            "Soon you'll be carrion for me to feast on!"
        ]
        super().__init__("Desert Vulture", CharacterType.ENEMY, x, y, dialogue)
        self.health = 70
        self.attack_power = 18
        self.special_abilities = ["Dive Bomb"]

class Coyote(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Howl! The pack hunts tonight!",
            "You're far from water, little duck!"
        ]
        super().__init__("Desert Coyote", CharacterType.ENEMY, x, y, dialogue)
        self.health = 90
        self.attack_power = 22
        self.special_abilities = ["Pack Hunt"]

# Mountain Animals
class Eagle(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "SCREECH! I soar above these peaks!",
            "From up high, I can see the path ahead.",
            "Let me be your eyes in the sky, brave duck!"
        ]
        super().__init__("Majestic Eagle", CharacterType.FRIEND, x, y, dialogue)
        self.special_abilities = ["Aerial Scout"]
        self.inventory = {"Mountain Map": 1}

class MountainGoat(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Baa! These cliffs are my home!",
            "I can show you the safe paths through the mountains.",
            "Watch out for the aggressive goats - they're not like me!"
        ]
        super().__init__("Friendly Mountain Goat", CharacterType.FRIEND, x, y, dialogue)
        self.special_abilities = ["Mountain Climbing"]

class MountainLion(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "ROAR! This mountain belongs to me!",
            "You've climbed your last peak, duck!"
        ]
        super().__init__("Mountain Lion", CharacterType.ENEMY, x, y, dialogue)
        self.health = 110
        self.attack_power = 28
        self.special_abilities = ["Pounce", "Mountain Roar"]

class Yak(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Moo! These heights make me aggressive!",
            "I'll ram you off this mountain!"
        ]
        super().__init__("Angry Yak", CharacterType.ENEMY, x, y, dialogue)
        self.health = 130
        self.attack_power = 32
        self.special_abilities = ["Mountain Ram"]

# Swamp Animals
class Frog(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Ribbit! Welcome to our swamp, fellow water-lover!",
            "The waters here are treacherous, but I know the safe spots.",
            "Hop along with me, duck friend!"
        ]
        super().__init__("Friendly Frog", CharacterType.FRIEND, x, y, dialogue)
        self.special_abilities = ["Swamp Navigation"]
        self.inventory = {"Lily Pad": 2}

class Turtle(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Slow and steady wins the race, young duck.",
            "I've been in this swamp for centuries.",
            "Let my wisdom guide you through these murky waters."
        ]
        super().__init__("Ancient Turtle", CharacterType.FRIEND, x, y, dialogue)
        self.special_abilities = ["Ancient Wisdom"]
        self.inventory = {"Swamp Map": 1, "Wisdom Scroll": 1}

class Alligator(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "SNAP! Fresh duck for dinner!",
            "These swamp waters will be your grave!"
        ]
        super().__init__("Swamp Alligator", CharacterType.ENEMY, x, y, dialogue)
        self.health = 140
        self.attack_power = 35
        self.special_abilities = ["Death Roll", "Swamp Ambush"]

class PoisonFrog(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Ribbit... my skin is deadly to touch!",
            "One lick and you're done for!"
        ]
        super().__init__("Poison Dart Frog", CharacterType.ENEMY, x, y, dialogue)
        self.health = 50
        self.attack_power = 15
        self.special_abilities = ["Poison Touch", "Toxic Cloud"]

class SwampRat(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Squeak! Disease and filth follow me!",
            "I'll gnaw your bones clean!"
        ]
        super().__init__("Diseased Swamp Rat", CharacterType.ENEMY, x, y, dialogue)
        self.health = 40
        self.attack_power = 12
        self.special_abilities = ["Disease Bite"]

# Underworld Animals
class PhoenixBird(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "I am reborn from ashes, as you shall be reborn from trials!",
            "The flames of determination burn within you, duck.",
            "Let my fire light your way through the darkness!"
        ]
        super().__init__("Phoenix", CharacterType.FRIEND, x, y, dialogue)
        self.health = 200
        self.special_abilities = ["Rebirth", "Healing Flames"]
        self.inventory = {"Phoenix Feather": 1}

class DragonBear(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "ROOOOOAR! I am the terror of the underworld!",
            "Your quest ends here, foolish duck!",
            "Feel the power of dragon fire!"
        ]
        super().__init__("Dragon Bear", CharacterType.ENEMY, x, y, dialogue)
        self.health = 300
        self.max_health = 300
        self.attack_power = 50
        self.width = 64
        self.height = 64
        self.special_abilities = ["Dragon Breath", "Bear Maul", "Inferno Roar"]

class DemonWolf(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Grrrr... the shadows whisper your doom!",
            "I hunt souls in this realm!"
        ]
        super().__init__("Demon Wolf", CharacterType.ENEMY, x, y, dialogue)
        self.health = 180
        self.attack_power = 40
        self.special_abilities = ["Shadow Strike", "Soul Howl"]

class ShadowSnake(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Hissss... I am one with the darkness...",
            "My venom corrupts both body and soul!"
        ]
        super().__init__("Shadow Snake", CharacterType.ENEMY, x, y, dialogue)
        self.health = 120
        self.attack_power = 30
        self.special_abilities = ["Shadow Venom", "Darkness Coil"]

# Existing characters with enhanced abilities
class Snake(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Hissss... You shall not passs!",
            "I guard thessse keysss with my life!",
            "Prepare for battle, duck!"
        ]
        super().__init__("Venomous Snake", CharacterType.ENEMY, x, y, dialogue)
        self.attack_power = 15
        self.health = 60
        self.max_health = 60
        self.special_abilities = ["Venom Bite"]

class Goat(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Baaah! This is MY territory!",
            "You think you can just waltz through here?",
            "I'll ram you into next week!"
        ]
        super().__init__("Stubborn Goat", CharacterType.ENEMY, x, y, dialogue)
        self.attack_power = 20
        self.health = 80
        self.max_health = 80
        self.special_abilities = ["Ram Attack"]

class Rabbit(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Oh my! A brave duck on a quest!",
            "I know these lands well, let me help you!",
            "Together we can find those keys!"
        ]
        super().__init__("Helpful Rabbit", CharacterType.FRIEND, x, y, dialogue)
        self.attack_power = 8
        self.health = 40
        self.max_health = 40
        self.special_abilities = ["Quick Hop"]
        self.inventory = {"Carrot": 2}

class Owl(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Hoot hoot! I am wise and old.",
            "The path ahead is treacherous, young duck.",
            "Take this wisdom: not all keys open the right doors."
        ]
        super().__init__("Wise Owl", CharacterType.FRIEND, x, y, dialogue)
        self.attack_power = 12
        self.health = 70
        self.max_health = 70
        self.special_abilities = ["Night Vision", "Wisdom Share"]
        self.inventory = {"Wisdom Scroll": 1}

class Wolf(AnimalCharacter):
    def __init__(self, x, y):
        dialogue = [
            "Grrrr... Fresh meat!",
            "I haven't eaten duck in ages!",
            "Your quest ends here!"
        ]
        super().__init__("Hungry Wolf", CharacterType.ENEMY, x, y, dialogue)
        self.attack_power = 25
        self.health = 100
        self.max_health = 100
        self.special_abilities = ["Pack Hunt", "Howl"]

class CharacterFactory:
    @staticmethod
    def create_character_for_biome(biome, x, y, character_type):
        """Create appropriate character for the given biome"""
        if biome == Biome.FOREST:
            if character_type == CharacterType.FRIEND:
                return random.choice([Rabbit(x, y), Owl(x, y), Squirrel(x, y)])
            elif character_type == CharacterType.ENEMY:
                return random.choice([Wolf(x, y), Bear(x, y), WildBoar(x, y)])
            elif character_type == CharacterType.BOSS:
                return Bear(x, y)  # Forest boss
                
        elif biome == Biome.DESERT:
            if character_type == CharacterType.FRIEND:
                return random.choice([Camel(x, y), Meerkat(x, y)])
            elif character_type == CharacterType.ENEMY:
                return random.choice([Snake(x, y), Scorpion(x, y), Vulture(x, y), Coyote(x, y)])
            elif character_type == CharacterType.BOSS:
                return Coyote(x, y)  # Desert boss
                
        elif biome == Biome.MOUNTAIN:
            if character_type == CharacterType.FRIEND:
                return random.choice([Eagle(x, y), MountainGoat(x, y)])
            elif character_type == CharacterType.ENEMY:
                return random.choice([Goat(x, y), MountainLion(x, y), Yak(x, y)])
            elif character_type == CharacterType.BOSS:
                return MountainLion(x, y)  # Mountain boss
                
        elif biome == Biome.SWAMP:
            if character_type == CharacterType.FRIEND:
                return random.choice([Frog(x, y), Turtle(x, y)])
            elif character_type == CharacterType.ENEMY:
                return random.choice([Alligator(x, y), PoisonFrog(x, y), SwampRat(x, y)])
            elif character_type == CharacterType.BOSS:
                return Alligator(x, y)  # Swamp boss
                
        else:  # TUNDRA, VOLCANO, OCEAN, CAVE, SKY, GRASSLAND
            if character_type == CharacterType.FRIEND:
                return random.choice([PhoenixBird(x, y), Rabbit(x, y)])
            elif character_type == CharacterType.ENEMY:
                return random.choice([DragonBear(x, y), DemonWolf(x, y), ShadowSnake(x, y)])
            elif character_type == CharacterType.BOSS:
                return DragonBear(x, y)  # Ultimate boss
                
        # Fallback
        return Rabbit(x, y)
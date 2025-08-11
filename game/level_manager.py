import pygame
import random
from characters import *
from items import Key, Door, BiomeItem
from physics_system import Platform
from quest_system import Quest, QuestType, QuestManager
from procedural_generator import ProceduralGenerator
from camera import Camera

class BiomeEnvironment:
    def __init__(self, biome_type):
        self.biome_type = biome_type
        self.background_color = self.get_background_color()
        self.environmental_effects = self.get_environmental_effects()
        self.ambient_items = self.get_ambient_items()
        
    def get_background_color(self):
        colors = {
            Biome.GRASSLAND: (124, 252, 0),    # Lawn green
            Biome.FOREST: (34, 139, 34),       # Forest green
            Biome.DESERT: (238, 203, 173),     # Navajo white
            Biome.MOUNTAIN: (105, 105, 105),   # Dim gray
            Biome.SWAMP: (107, 142, 35),       # Olive drab
            Biome.TUNDRA: (176, 224, 230),     # Powder blue
            Biome.VOLCANO: (139, 0, 0),        # Dark red
            Biome.OCEAN: (0, 191, 255),        # Deep sky blue
            Biome.CAVE: (47, 79, 79),          # Dark slate gray
            Biome.SKY: (135, 206, 235)         # Sky blue
        }
        return colors.get(self.biome_type, (128, 128, 128))
    
    def get_environmental_effects(self):
        effects = {
            Biome.DESERT: ["heat_damage", "mirages"],
            Biome.TUNDRA: ["cold_damage", "ice_slipping"],
            Biome.VOLCANO: ["fire_damage", "lava_flows"],
            Biome.SWAMP: ["poison_gas", "quicksand"],
            Biome.MOUNTAIN: ["thin_air", "falling_rocks"],
            Biome.OCEAN: ["drowning", "strong_currents"]
        }
        return effects.get(self.biome_type, [])
    
    def get_ambient_items(self):
        items = {
            Biome.GRASSLAND: ["Flowers", "Grass", "Rocks"],
            Biome.FOREST: ["Trees", "Mushrooms", "Fallen Logs"],
            Biome.DESERT: ["Cacti", "Sand Dunes", "Oasis"],
            Biome.MOUNTAIN: ["Boulders", "Cliffs", "Snow Patches"],
            Biome.SWAMP: ["Lily Pads", "Dead Trees", "Mist"],
            Biome.TUNDRA: ["Ice Blocks", "Snow Drifts", "Frozen Lakes"],
            Biome.VOLCANO: ["Lava Pools", "Volcanic Rocks", "Steam Vents"],
            Biome.OCEAN: ["Coral Reefs", "Seaweed", "Waves"],
            Biome.CAVE: ["Stalactites", "Crystal Formations", "Underground Pools"]
        }
        return items.get(self.biome_type, [])

class Level:
    def __init__(self, level_number):
        self.level_number = level_number
        self.biome = self.determine_biome(level_number)
        self.environment = BiomeEnvironment(self.biome)
        self.characters = []
        self.keys = []
        self.platforms = []
        self.doors = []
        self.biome_items = []
        self.quest_manager = QuestManager()
        self.is_completed = False
        
        self.generate_level_content()
        self.generate_platforms()
        self.generate_quests()
    
    def determine_biome(self, level_number):
        """Determine biome based on level number"""
        if level_number <= 20:
            return Biome.GRASSLAND
        elif level_number <= 40:
            return Biome.FOREST
        elif level_number <= 60:
            return Biome.DESERT
        elif level_number <= 80:
            return Biome.MOUNTAIN
        elif level_number <= 100:
            return Biome.TUNDRA
        elif level_number <= 120:
            return Biome.VOLCANO
        elif level_number <= 140:
            return Biome.SWAMP
        elif level_number <= 160:
            return Biome.OCEAN
        elif level_number <= 180:
            return Biome.CAVE
        else:
            return Biome.SKY
    
    def generate_level_content(self):
        # Generate biome-appropriate characters
        num_characters = min(2 + (self.level_number // 15), 6)
        
        for i in range(num_characters):
            x = random.randint(100, 900)
            y = random.randint(100, 600)
            
            # Determine character type based on level progression
            if self.level_number % 20 == 0:  # Boss levels
                character = CharacterFactory.create_character_for_biome(
                    self.biome, x, y, CharacterType.BOSS
                )
            else:
                # Mix of friends and enemies
                char_type = random.choice([CharacterType.FRIEND, CharacterType.ENEMY, CharacterType.ENEMY])
                character = CharacterFactory.create_character_for_biome(
                    self.biome, x, y, char_type
                )
            
            self.characters.append(character)
        
        # Generate biome-specific items
        for item_name in random.sample(self.environment.ambient_items, 
                                     min(3, len(self.environment.ambient_items))):
            x = random.randint(50, 950)
            y = random.randint(50, 700)
            self.biome_items.append(BiomeItem(item_name, x, y, self.biome))
        
        # Generate key (except for special levels)
        if self.level_number not in [100, 200]:
            key_x = random.randint(200, 800)
            key_y = random.randint(200, 500)
            self.keys.append(Key(f"Level {self.level_number} Key", key_x, key_y, self.level_number))
        
        # Generate door to next level
        door_x = random.randint(700, 900)
        door_y = random.randint(300, 500)
        self.doors.append(Door(door_x, door_y, self.level_number + 1))
    
    def generate_platforms(self):
        # Ground platforms
        for i in range(0, 1024, 128):
            self.platforms.append(Platform(i, 700, 128, 68, "normal"))
        
        # Random platforms for platforming
        platform_count = random.randint(3, 7)
        for _ in range(platform_count):
            x = random.randint(100, 800)
            y = random.randint(200, 600)
            width = random.randint(80, 200)
            height = 20
            platform_type = self.get_platform_type_for_biome()
            self.platforms.append(Platform(x, y, width, height, platform_type))
    
    def get_platform_type_for_biome(self):
        platform_types = {
            Biome.GRASSLAND: "grass",
            Biome.FOREST: "normal",
            Biome.DESERT: "stone",
            Biome.MOUNTAIN: "stone",
            Biome.TUNDRA: "ice",
            Biome.VOLCANO: "lava"
        }
        return platform_types.get(self.biome, "normal")
    
    def generate_quests(self):
        # Help quest - talk to friendly character
        if random.random() < 0.7:  # 70% chance
            quest = Quest(
                f"help_{self.level_number}",
                "Help a Friend",
                "Find and help a friendly animal in need.",
                QuestType.HELP_FRIEND,
                {'level': self.level_number, 'amount': 1},
                {'key': {'name': f'Level {self.level_number} Key', 'level': self.level_number}, 'experience': 50}
            )
            self.quest_manager.add_quest(quest)
        
        # Combat quest - defeat enemies
        enemy_count = len([c for c in self.characters if c.character_type == CharacterType.ENEMY])
        if enemy_count > 0:
            quest = Quest(
                f"defeat_{self.level_number}",
                "Clear the Area",
                f"Defeat {enemy_count} enemies to secure the area.",
                QuestType.DEFEAT_ENEMY,
                {'level': self.level_number, 'amount': enemy_count},
                {'key': {'name': f'Level {self.level_number} Combat Key', 'level': self.level_number}, 'experience': 75}
            )
            self.quest_manager.add_quest(quest)
    
    def update(self, player):
        # Apply environmental effects
        self.apply_environmental_effects(player)
        
        # Check for key collection
        for key in self.keys[:]:
            if player.get_rect().colliderect(key.get_rect()):
                player.add_key(key)
                self.keys.remove(key)
        
        # Check for biome item collection
        for item in self.biome_items[:]:
            if player.get_rect().colliderect(item.get_rect()):
                from items import Item
                # Create proper Item object instead of passing string
                item_obj = Item(item.name, "misc", 0, f"A {item.name} from the {self.biome.value}")
                player.inventory.add_item(item_obj)
                self.biome_items.remove(item)
        
        # Check for door interaction
        for door in self.doors:
            if player.get_rect().colliderect(door.get_rect()):
                if player.use_key(door):
                    self.is_completed = True
                    return door.leads_to_level
        
        return None
    
    def apply_environmental_effects(self, player):
        """Apply biome-specific environmental effects"""
        for effect in self.environment.environmental_effects:
            if effect == "heat_damage" and random.randint(1, 300) == 1:
                if SpecialAbility.FIRE_RESISTANCE not in player.unlocked_abilities:
                    player.health -= 1
            elif effect == "cold_damage" and random.randint(1, 400) == 1:
                player.health -= 1
            elif effect == "poison_gas" and random.randint(1, 250) == 1:
                player.health -= 2
    
    def draw(self, screen):
        # Draw blue sky background
        screen.fill((135, 206, 235))  # Sky blue
        
        # Draw white clouds
        self.draw_clouds(screen)
        
        # Draw biome-specific background elements
        self.draw_biome_background(screen)
        
        # Draw level info
        font = pygame.font.Font(None, 36)
        level_text = font.render(f"Level {self.level_number} - {self.biome.value.title()}", True, (255, 255, 255))
        screen.blit(level_text, (10, 50))
        
        # Draw platforms
        for platform in self.platforms:
            platform.draw(screen)
        
        # Draw characters
        for character in self.characters:
            character.draw(screen)
        
        # Draw keys
        for key in self.keys:
            key.draw(screen)
        
        # Draw biome items
        for item in self.biome_items:
            item.draw(screen)
        
        # Draw doors
        for door in self.doors:
            door.draw(screen)
    
    def draw_clouds(self, screen):
        """Draw white fluffy clouds"""
        import math
        import time
        
        # Create moving clouds
        cloud_positions = [
            (100, 80), (300, 60), (500, 90), (700, 70), (900, 85),
            (150, 150), (400, 130), (650, 140), (850, 160)
        ]
        
        for i, (base_x, y) in enumerate(cloud_positions):
            # Make clouds move slowly
            offset = (time.time() * 10 + i * 50) % 1200
            x = (base_x + offset) % 1200 - 100
            
            # Draw cloud as multiple overlapping circles
            cloud_color = (255, 255, 255, 180)  # Semi-transparent white
            
            # Create cloud surface with alpha
            cloud_surface = pygame.Surface((80, 40), pygame.SRCALPHA)
            
            # Draw overlapping circles to form cloud shape
            pygame.draw.circle(cloud_surface, cloud_color, (20, 20), 15)
            pygame.draw.circle(cloud_surface, cloud_color, (35, 25), 12)
            pygame.draw.circle(cloud_surface, cloud_color, (50, 20), 10)
            pygame.draw.circle(cloud_surface, cloud_color, (60, 15), 8)
            pygame.draw.circle(cloud_surface, cloud_color, (10, 25), 10)
            
            screen.blit(cloud_surface, (x, y))
    
    def draw_biome_background(self, screen):
        """Draw biome-specific background elements"""
        if self.biome == Biome.FOREST:
            # Draw trees in fixed positions to avoid random placement each frame
            tree_positions = [(150, 400), (350, 450), (550, 380), (750, 420), (950, 390)]
            for x, y in tree_positions:
                pygame.draw.circle(screen, (0, 100, 0), (x, y), 20)
        
        elif self.biome == Biome.DESERT:
            # Draw sand dunes in fixed positions
            dune_positions = [(200, 550), (500, 580), (800, 560)]
            for x, y in dune_positions:
                pygame.draw.ellipse(screen, (194, 178, 128), (x, y, 200, 50))
        
        elif self.biome == Biome.MOUNTAIN:
            # Draw mountain peaks
            points = [(0, 768), (200, 200), (400, 300), (600, 150), (800, 250), (1024, 768)]
            pygame.draw.polygon(screen, (139, 137, 137), points)
        
        elif self.biome == Biome.TUNDRA:
            # Draw ice patches in fixed positions
            ice_positions = [(100, 300), (300, 250), (500, 350), (700, 280), (900, 320), (150, 500), (450, 480), (750, 520)]
            for x, y in ice_positions:
                pygame.draw.circle(screen, (240, 248, 255), (x, y), 30)

class LevelManager:
    def __init__(self):
        self.current_level = 1
        self.levels = {}
        self.procedural_generator = ProceduralGenerator()
        self.active_chunks = {}
        self.camera = Camera(1024, 768)
        self.load_level(1)
    
    def load_level(self, level_number):
        if level_number not in self.levels:
            if level_number == 100:
                self.levels[level_number] = BossLevel(level_number)
            elif level_number == 200:
                self.levels[level_number] = FinalLevel(level_number)
            else:
                self.levels[level_number] = Level(level_number)
        
        self.current_level = level_number
        return self.levels[level_number]
    
    def get_current_level(self):
        return self.levels[self.current_level]
    
    def advance_to_level(self, level_number):
        return self.load_level(level_number)
    
    def get_chunks_in_view(self, camera_x, screen_width):
        # Calculate which chunks are currently visible
        chunk_width = 1024
        start_chunk = max(0, int((camera_x - screen_width) // chunk_width))
        end_chunk = int((camera_x + screen_width * 2) // chunk_width) + 1
        
        visible_chunks = []
        for chunk_x in range(start_chunk, end_chunk):
            chunk = self.procedural_generator.get_chunk(chunk_x)
            visible_chunks.append(chunk)
            
        return visible_chunks
        
    def get_visible_objects(self, camera_x, screen_width):
        chunks = self.get_chunks_in_view(camera_x, screen_width)
        
        all_platforms = []
        all_enemies = []
        all_items = []
        all_doors = []
        
        for chunk in chunks:
            all_platforms.extend(chunk['platforms'])
            all_enemies.extend(chunk['enemies'])
            all_items.extend(chunk['items'])
            all_doors.extend(chunk['doors'])
            
        return all_platforms, all_enemies, all_items, all_doors

class BossLevel(Level):
    def __init__(self, level_number):
        super().__init__(level_number)
        self.boss = AncientDragon(400, 300)
        self.characters = [self.boss]
        self.keys = []  # No regular keys in boss level
        self.platforms = []  # Clear platforms and regenerate for boss level
        self.generate_platforms()

class FinalLevel(Level):
    def __init__(self, level_number):
        super().__init__(level_number)
        self.mystery_chest = self.create_mystery_chest()
        self.characters = []
        self.keys = []
        self.platforms = []  # Clear platforms and regenerate for final level
        self.generate_platforms()
    
    def create_mystery_chest(self):
        chest = pygame.Surface((48, 48))
        chest.fill((255, 215, 0))  # Gold
        return chest
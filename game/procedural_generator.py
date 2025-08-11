import random
import pygame
from physics_system import Platform
from characters import CharacterFactory, CharacterType, Biome
from items import BiomeItem, Door

class ProceduralGenerator:
    def __init__(self):
        self.chunk_width = 1024
        self.chunk_height = 768
        self.generated_chunks = {}
        self.current_biome = Biome.GRASSLAND
        self.difficulty_level = 1
        self.terrain_height = 650  # Base terrain height
        
    def get_chunk(self, chunk_x):
        if chunk_x not in self.generated_chunks:
            self.generated_chunks[chunk_x] = self.generate_chunk(chunk_x)
        return self.generated_chunks[chunk_x]
        
    def generate_chunk(self, chunk_x):
        chunk = {
            'platforms': [],
            'enemies': [],
            'items': [],
            'doors': []
        }
        
        # Determine biome based on distance
        distance = chunk_x * self.chunk_width
        if distance > 10000:
            self.current_biome = Biome.FOREST
        elif distance > 20000:
            self.current_biome = Biome.DESERT
        elif distance > 30000:
            self.current_biome = Biome.MOUNTAIN
            
        # Generate varied terrain with green blocks
        start_x = chunk_x * self.chunk_width
        self.generate_varied_terrain(chunk, start_x)
            
        # Generate floating platforms
        platform_count = random.randint(3, 8)
        for _ in range(platform_count):
            x = start_x + random.randint(100, self.chunk_width - 200)
            y = random.randint(200, 600)
            width = random.randint(100, 300)
            height = 20
            chunk['platforms'].append(
                Platform(x, y, width, height, self.get_platform_type())
            )
            
        # Generate enemies on ground (following terrain)
        enemy_count = random.randint(2, 5)
        for _ in range(enemy_count):
            x = start_x + random.randint(100, self.chunk_width - 100)
            # Find ground height at this x position
            ground_y = self.get_ground_height_at_x(chunk['platforms'], x)
            y = ground_y - 32  # Place enemy on top of ground
            enemy = CharacterFactory.create_character_for_biome(
                self.current_biome, x, y, CharacterType.ENEMY
            )
            chunk['enemies'].append(enemy)
            
        # Generate door to next section every 5 chunks
        if chunk_x % 5 == 4:
            door_x = start_x + self.chunk_width - 100
            ground_y = self.get_ground_height_at_x(chunk['platforms'], door_x)
            door_y = ground_y - 64  # Place door on ground
            chunk['doors'].append(Door(door_x, door_y, chunk_x + 1))
            
        return chunk
    
    def generate_varied_terrain(self, chunk, start_x):
        """Generate varied terrain with hills, valleys, and green blocks"""
        terrain_points = []
        
        # Create terrain height variation
        for i in range(0, self.chunk_width + 64, 64):
            # Add some randomness to terrain height
            height_variation = random.randint(-100, 100)
            terrain_y = self.terrain_height + height_variation
            
            # Clamp terrain height to reasonable bounds
            terrain_y = max(500, min(700, terrain_y))
            terrain_points.append((start_x + i, terrain_y))
        
        # Generate platforms following the terrain curve
        for i in range(len(terrain_points) - 1):
            x1, y1 = terrain_points[i]
            x2, y2 = terrain_points[i + 1]
            
            # Interpolate between points to create smooth terrain
            steps = 64 // 32  # Number of 32-pixel blocks
            for step in range(steps):
                x = x1 + (step * 32)
                # Linear interpolation for smooth terrain
                progress = step / steps
                y = int(y1 + (y2 - y1) * progress)
                
                # Create green grass blocks
                chunk['platforms'].append(
                    Platform(x, y, 32, 68, "grass")
                )
                
                # Add some underground blocks for depth
                for depth in range(1, 4):
                    chunk['platforms'].append(
                        Platform(x, y + (depth * 32), 32, 32, "dirt")
                    )
    
    def get_ground_height_at_x(self, platforms, x):
        """Find the ground height at a specific x coordinate"""
        ground_platforms = [p for p in platforms if p.platform_type in ["grass", "dirt"]]
        
        for platform in ground_platforms:
            if platform.rect.left <= x <= platform.rect.right:
                return platform.rect.top
        
        return self.terrain_height  # Default height
        
    def get_platform_type(self):
        types = {
            Biome.GRASSLAND: "grass",
            Biome.FOREST: "grass",
            Biome.DESERT: "stone",
            Biome.MOUNTAIN: "stone",
            Biome.TUNDRA: "ice"
        }
        return types.get(self.current_biome, "normal")
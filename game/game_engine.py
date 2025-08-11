import pygame
from combat_system import CombatSystem
from dialogue_system import DialogueSystem
from tutorial_system import TutorialSystem
from abilities import SpecialAbility
from quest_system import QuestType
from characters import CharacterType
from camera import Camera

class GameEngine:
    def __init__(self, screen, player, level_manager, character_manager):
        self.screen = screen
        self.player = player
        self.level_manager = level_manager
        self.character_manager = character_manager
        self.combat_system = CombatSystem()
        self.dialogue_system = DialogueSystem()
        self.tutorial_system = TutorialSystem()
        self.camera = Camera(screen.get_width(), screen.get_height())
        
        self.game_state = "playing"  # playing, combat, dialogue, tutorial
        self.keys_pressed = set()
        self.show_inventory = False
        self.show_abilities = False
        
    def handle_event(self, event):
        # Tutorial system has highest priority
        if event.type == pygame.KEYDOWN and event.key == pygame.K_h:
            self.tutorial_system.toggle()
            if self.tutorial_system.active:
                self.game_state = "tutorial"
            else:
                self.game_state = "playing"
            return
        
        # Handle tutorial input if active
        if self.tutorial_system.active:
            self.tutorial_system.handle_input(event)
            if not self.tutorial_system.active:
                self.game_state = "playing"
            return
        
        # Handle dialogue input if in dialogue mode
        if self.game_state == "dialogue":
            self.dialogue_system.handle_input(event)
            if not self.dialogue_system.active:
                self.game_state = "playing"
            return
        
        # Handle combat input if in combat mode
        if self.game_state == "combat":
            self.combat_system.handle_input(event)
            return
        
        if event.type == pygame.KEYDOWN:
            self.keys_pressed.add(event.key)
            
            if event.key == pygame.K_SPACE:
                self.interact_with_nearby_characters()
            elif event.key == pygame.K_i:
                self.show_inventory = not self.show_inventory
            elif event.key == pygame.K_k:
                self.show_abilities = not self.show_abilities
            elif event.key == pygame.K_1:
                self.player.use_ability(SpecialAbility.DASH)
            elif event.key == pygame.K_2:
                self.player.use_ability(SpecialAbility.HEAL)
            elif event.key == pygame.K_3:
                self.player.use_ability(SpecialAbility.SHIELD)
            elif event.key == pygame.K_4:
                self.player.use_ability(SpecialAbility.FLIGHT)
            elif event.key == pygame.K_5:
                self.player.use_ability(SpecialAbility.STEALTH)
        
        elif event.type == pygame.KEYUP:
            self.keys_pressed.discard(event.key)
    
    def update(self):
        keys_pressed = pygame.key.get_pressed()
        if self.game_state == "playing":
            self.player.handle_input(keys_pressed)
            
            # Update camera to follow player
            self.camera.update(self.player)
            
            # Get current level platforms for physics - THIS IS THE FIX
            current_level = self.level_manager.get_current_level()
            
            # Update player physics with current level platforms
            self.player.update_position(current_level.platforms)
            
            # Update characters
            for character in current_level.characters:
                if hasattr(character, 'update'):
                    character.update(self.player)
            
            next_level = current_level.update(self.player)
            
            if next_level:
                if next_level == 101:  # After boss battle
                    self.show_plot_twist()
                    next_level = 200
                
                self.level_manager.advance_to_level(next_level)
                self.player.current_level = next_level
                self.player.current_biome = current_level.biome.value
        
        elif self.game_state == "combat":
            self.combat_system.update()
        
        elif self.game_state == "dialogue":
            self.dialogue_system.update()
    
    def handle_movement(self):
        self.player.handle_input(self.keys_pressed)
        
        # Update physics
        current_level = self.level_manager.get_current_level()
        platform_rects = [p.rect for p in current_level.platforms]
        self.player.update_position(platform_rects)
        
        # Keep player in bounds
        if self.player.x < 0:
            self.player.x = 0
        elif self.player.x > 1024 - self.player.width:
            self.player.x = 1024 - self.player.width
        
        # Respawn if fallen off screen
        if self.player.y > 800:
            self.player.x = 100
            self.player.y = 600
            self.player.vel_y = 0
            self.player.health -= 10  # Damage for falling
    
    def interact_with_nearby_characters(self):
        current_level = self.level_manager.get_current_level()
        player_rect = self.player.get_rect()
        
        for character in current_level.characters:
            char_rect = character.get_rect()
            # Check if close enough (within 50 pixels)
            if (abs(player_rect.centerx - char_rect.centerx) < 50 and 
                abs(player_rect.centery - char_rect.centery) < 50):
                
                if character.character_type.value == "enemy":
                    self.start_combat(character)
                else:
                    self.start_dialogue(character)
                    # Check for quest completion
                    self.check_quest_completion(character)
                break
    
    def start_combat(self, enemy):
        self.game_state = "combat"
        self.combat_system.start_battle(self.player, enemy)
    
    def start_dialogue(self, character):
        dialogue = character.interact(self.player)
        if dialogue:
            self.game_state = "dialogue"
            self.dialogue_system.start_dialogue(dialogue, character)
    
    def check_quest_completion(self, character):
        current_level = self.level_manager.get_current_level()
        
        # Check help quests
        for quest in current_level.quest_manager.active_quests:
            if quest.quest_type == QuestType.HELP_FRIEND and character.character_type == CharacterType.FRIEND:
                if quest.update_progress():
                    current_level.quest_manager.complete_quest(quest.quest_id, self.player)
                    self.show_quest_completion(quest)
    
    def show_quest_completion(self, quest):
        completion_text = [
            f"Quest Completed: {quest.title}",
            f"Reward: {quest.reward_description}"
        ]
        self.dialogue_system.start_dialogue(completion_text, None)
    
    def show_plot_twist(self):
        plot_twist_text = [
            "WAIT! The boss reveals a shocking truth!",
            "All the keys you've collected are FAKE!",
            "The real key is hidden in level 200!",
            "You must travel there and return to unlock the mystery chest!"
        ]
        self.dialogue_system.start_dialogue(plot_twist_text, None)
    
    def render(self):
        # Fill with sky blue background
        self.screen.fill((135, 206, 235))
        
        # Get current level and its objects - THIS IS THE FIX
        current_level = self.level_manager.get_current_level()
        
        # Draw platforms with camera offset
        for platform in current_level.platforms:
            platform_rect = self.camera.apply(platform.rect)
            if platform_rect.right > 0 and platform_rect.left < self.screen.get_width():
                pygame.draw.rect(self.screen, platform.get_color(), platform_rect)
                pygame.draw.rect(self.screen, (0, 0, 0), platform_rect, 2)
        
        # Draw enemies with camera offset
        for character in current_level.characters:
            if hasattr(character, 'character_type') and character.character_type.value == "enemy":
                char_rect = self.camera.apply(character.get_rect())
                if char_rect.right > 0 and char_rect.left < self.screen.get_width():
                    character.draw(self.screen)
        
        # Draw player with camera offset
        player_rect = self.camera.apply(self.player.get_rect())
        self.screen.blit(self.player.sprite, player_rect)
        
        # Draw doors with camera offset
        for door in current_level.doors:
            door_rect = self.camera.apply(door.get_rect())
            if door_rect.right > 0 and door_rect.left < self.screen.get_width():
                door.draw(self.screen)
        
        # Draw keys
        for key in current_level.keys:
            key_rect = self.camera.apply(key.get_rect())
            if key_rect.right > 0 and key_rect.left < self.screen.get_width():
                key.draw(self.screen)
        
        # Draw UI
        self.draw_ui()
        
        # Draw overlays
        if self.show_inventory:
            self.draw_inventory()
        
        if self.show_abilities:
            self.draw_abilities()
        
        if self.game_state == "combat":
            self.combat_system.draw(self.screen)
        elif self.game_state == "dialogue":
            self.dialogue_system.draw(self.screen)
        elif self.tutorial_system.active:  # Tutorial can overlay any state
            self.tutorial_system.draw(self.screen)
    
    def draw_ui(self):
        font = pygame.font.Font(None, 24)
        
        # Player stats
        level_text = font.render(f"Level: {self.player.level} | XP: {self.player.experience}", True, (255, 255, 255))
        self.screen.blit(level_text, (10, 100))
        
        # Keys and companions
        key_text = font.render(f"Keys: {len(self.player.keys)}", True, (255, 255, 255))
        self.screen.blit(key_text, (10, 125))
        
        companion_text = font.render(f"Companions: {len(self.player.companions)}", True, (255, 255, 255))
        self.screen.blit(companion_text, (10, 150))
        
        # Current location
        location_text = font.render(f"Level {self.player.current_level} - {self.player.current_biome.title()}", True, (255, 255, 255))
        self.screen.blit(location_text, (10, 175))
        
        # Controls - Updated with tutorial key
        controls_text = font.render("H: Tutorial | I: Inventory | K: Abilities | SPACE: Interact", True, (255, 255, 255))
        self.screen.blit(controls_text, (10, 720))
    
    def draw_inventory(self):
        # Draw inventory overlay
        overlay = pygame.Surface((400, 300))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(200)
        self.screen.blit(overlay, (300, 200))
        
        font = pygame.font.Font(None, 24)
        title = font.render("INVENTORY", True, (255, 255, 255))
        self.screen.blit(title, (450, 220))
        
        y_offset = 250
        for item, quantity in self.player.inventory.items.items():
            item_text = font.render(f"{item}: {quantity}", True, (255, 255, 255))
            self.screen.blit(item_text, (320, y_offset))
            y_offset += 25
    
    def draw_abilities(self):
        # Draw abilities overlay
        overlay = pygame.Surface((500, 400))
        overlay.fill((0, 0, 50))
        overlay.set_alpha(220)
        self.screen.blit(overlay, (250, 150))
        
        font = pygame.font.Font(None, 24)
        title = font.render("SPECIAL ABILITIES", True, (255, 255, 255))
        self.screen.blit(title, (420, 170))
        
        y_offset = 200
        for ability, data in self.player.abilities.items():
            color = (0, 255, 0) if data["unlocked"] else (128, 128, 128)
            status = "UNLOCKED" if data["unlocked"] else f"Unlock at Level {data['unlock_level']}"
            
            ability_text = font.render(f"{data['name']}: {status}", True, color)
            self.screen.blit(ability_text, (270, y_offset))
            
            desc_text = font.render(data["description"], True, (200, 200, 200))
            self.screen.blit(desc_text, (270, y_offset + 20))
            
            y_offset += 45
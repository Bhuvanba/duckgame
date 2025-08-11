import pygame
import random
from enum import Enum

class CombatAction(Enum):
    ATTACK = "attack"
    DEFEND = "defend"
    USE_ABILITY = "use_ability"
    USE_ITEM = "use_item"
    FLEE = "flee"

class CombatSystem:
    def __init__(self):
        self.player = None
        self.enemy = None
        self.combat_active = False
        self.turn = "player"  # player or enemy
        self.combat_log = []
        self.selected_action = None
        self.player_action = None
        self.font = pygame.font.Font(None, 24)
        
    def start_battle(self, player, enemy):
        self.player = player
        self.enemy = enemy
        self.combat_active = True
        self.turn = "player"
        self.combat_log = [f"Battle started against {enemy.name}!"]
        
    def handle_player_action(self, action, target=None):
        if self.turn != "player" or not self.combat_active:
            return
            
        damage = 0
        message = ""
        
        if action == CombatAction.ATTACK:
            damage = self.calculate_damage(self.player, self.enemy)
            self.enemy.health -= damage
            message = f"Duck attacks {self.enemy.name} for {damage} damage!"
            
        elif action == CombatAction.DEFEND:
            self.player.defending = True
            message = "Duck takes a defensive stance!"
            
        elif action == CombatAction.USE_ABILITY:
            if target and self.player.can_use_ability(target):
                result = self.player.use_ability(target, self.enemy)
                message = result["message"]
                if "damage" in result:
                    self.enemy.health -= result["damage"]
                    
        elif action == CombatAction.FLEE:
            if random.random() < 0.7:  # 70% chance to flee
                message = "Duck successfully fled from battle!"
                self.end_battle("fled")
                return
            else:
                message = "Duck couldn't escape!"
        
        self.combat_log.append(message)
        
        if self.enemy.health <= 0:
            self.end_battle("victory")
        else:
            self.turn = "enemy"
            
    def enemy_turn(self):
        if self.turn != "enemy" or not self.combat_active:
            return
            
        # Simple AI: 70% attack, 20% special ability, 10% defend
        action_roll = random.random()
        
        if action_roll < 0.7:
            damage = self.calculate_damage(self.enemy, self.player)
            if hasattr(self.player, 'defending') and self.player.defending:
                damage = max(1, damage // 2)
                self.player.defending = False
            
            self.player.health -= damage
            message = f"{self.enemy.name} attacks Duck for {damage} damage!"
            
        elif action_roll < 0.9 and hasattr(self.enemy, 'special_abilities'):
            ability = random.choice(self.enemy.special_abilities)
            result = self.enemy.use_ability(ability, self.player)
            message = result["message"]
            if "damage" in result:
                self.player.health -= result["damage"]
        else:
            message = f"{self.enemy.name} takes a defensive stance!"
            
        self.combat_log.append(message)
        
        if self.player.health <= 0:
            self.end_battle("defeat")
        else:
            self.turn = "player"
            
    def calculate_damage(self, attacker, defender):
        base_damage = attacker.attack_power
        defense_reduction = defender.defense if hasattr(defender, 'defense') else 0
        random_factor = random.uniform(0.8, 1.2)
        
        damage = max(1, int((base_damage - defense_reduction) * random_factor))
        return damage
        
    def end_battle(self, result):
        self.combat_active = False
        
        if result == "victory":
            exp_gained = self.enemy.max_health // 2
            self.player.gain_experience(exp_gained)
            
            # Chance for enemy to join as companion
            if self.enemy.character_type.value == "enemy" and random.random() < 0.3:
                self.enemy.character_type = CharacterType.FRIEND
                self.player.add_companion(self.enemy)
                self.combat_log.append(f"{self.enemy.name} was impressed and joined your party!")
                
        elif result == "defeat":
            self.combat_log.append("Duck was defeated! Game Over!")
            
    def update(self):
        if self.combat_active and self.turn == "enemy":
            # Add delay for enemy turn
            pygame.time.wait(1000)
            self.enemy_turn()
            
    def draw(self, screen):
        if not self.combat_active:
            return
            
        # Draw combat UI background
        combat_bg = pygame.Surface((800, 200))
        combat_bg.fill((50, 50, 50))
        combat_bg.set_alpha(200)
        screen.blit(combat_bg, (112, 568))
        
        # Draw health bars
        self.draw_health_bar(screen, self.player, 150, 580, "Duck")
        self.draw_health_bar(screen, self.enemy, 550, 580, self.enemy.name)
        
        # Draw combat log
        log_y = 620
        for i, message in enumerate(self.combat_log[-3:]):
            text = self.font.render(message, True, (255, 255, 255))
            screen.blit(text, (120, log_y + i * 25))
            
        # Draw action buttons if player's turn
        if self.turn == "player":
            self.draw_action_buttons(screen)
            
    def draw_health_bar(self, screen, character, x, y, name):
        # Name
        name_text = self.font.render(name, True, (255, 255, 255))
        screen.blit(name_text, (x, y - 25))
        
        # Health bar background
        pygame.draw.rect(screen, (100, 0, 0), (x, y, 150, 20))
        
        # Health bar fill
        health_percentage = character.health / character.max_health
        pygame.draw.rect(screen, (0, 200, 0), (x, y, 150 * health_percentage, 20))
        
        # Health text
        health_text = self.font.render(f"{character.health}/{character.max_health}", True, (255, 255, 255))
        screen.blit(health_text, (x + 155, y))
        
    def draw_action_buttons(self, screen):
        buttons = [
            ("Attack", 120, 700),
            ("Defend", 220, 700),
            ("Ability", 320, 700),
            ("Item", 420, 700),
            ("Flee", 520, 700)
        ]
        
        for text, x, y in buttons:
            button_rect = pygame.Rect(x, y, 80, 30)
            pygame.draw.rect(screen, (70, 70, 70), button_rect)
            pygame.draw.rect(screen, (255, 255, 255), button_rect, 2)
            
            button_text = self.font.render(text, True, (255, 255, 255))
            text_rect = button_text.get_rect(center=button_rect.center)
            screen.blit(button_text, text_rect)
            
    def handle_input(self, event):
        if not self.combat_active:
            return
            
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:  # Attack
                self.player_action = CombatAction.ATTACK
            elif event.key == pygame.K_2:  # Defend
                self.player_action = CombatAction.DEFEND
            elif event.key == pygame.K_3:  # Use Ability
                self.player_action = CombatAction.USE_ABILITY
            elif event.key == pygame.K_4:  # Flee
                self.player_action = CombatAction.FLEE
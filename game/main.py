import pygame
import sys
from game_engine import GameEngine
from player import Duck
from level_manager import LevelManager
from character_manager import CharacterManager

class DuckQuestGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1024, 768))
        pygame.display.set_caption("Duck's Quest Adventure")
        self.clock = pygame.time.Clock()
        
        # Game components
        self.player = Duck(100, 600)  # Start at position (100, 600)
        self.level_manager = LevelManager()
        self.character_manager = CharacterManager()
        self.game_engine = GameEngine(self.screen, self.player, self.level_manager, self.character_manager)
        
        self.running = True
    
    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                self.game_engine.handle_event(event)
            
            self.game_engine.update()
            self.game_engine.render()
            
            pygame.display.flip()
            self.clock.tick(60)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    game = DuckQuestGame()
    game.run()
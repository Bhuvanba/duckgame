import pygame

class TutorialSystem:
    def __init__(self):
        self.active = False
        self.font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 32)
        self.small_font = pygame.font.Font(None, 20)
        
        self.tutorial_content = {
            "Basic Controls": [
                "WASD or Arrow Keys: Move your duck",
                "SPACE: Interact with characters/objects",
                "ESC: Close this tutorial menu",
                "H: Open/Close this tutorial (anytime!)"
            ],
            "Character Interactions": [
                "Green squares = Friendly animals (talk to them)",
                "Red squares = Enemy animals (fight them)",
                "Walk near characters and press SPACE to interact",
                "In dialogue: SPACE/ENTER to advance text"
            ],
            "Combat System": [
                "When fighting enemies, use these keys:",
                "1: Attack the enemy",
                "2: Defend (reduce incoming damage)",
                "3: Use special ability",
                "4: Flee from battle"
            ],
            "Inventory & Abilities": [
                "I: Toggle inventory display",
                "K: Toggle abilities display",
                "1-5: Use unlocked special abilities:",
                "  1: Dash (Level 5)",
                "  2: Heal (Level 10)",
                "  3: Shield (Level 15)",
                "  4: Flight (Level 20)",
                "  5: Stealth (Level 25)"
            ],
            "Game Objective": [
                "Collect keys from each level (1-100)",
                "Talk to friendly animals for help",
                "Fight enemies to gain experience",
                "Defeat the boss at level 100",
                "Discover the plot twist!",
                "Reach level 200 for the mystery chest"
            ],
            "Environments": [
                "Levels 1-20: Grassland (Rabbits, Squirrels)",
                "Levels 21-40: Forest (Bears, Wolves, Owls)",
                "Levels 41-60: Desert (Camels, Scorpions)",
                "Levels 61-80: Mountain (Eagles, Mountain Lions)",
                "Levels 81-100: Tundra (Boss Battle!)",
                "Levels 101-200: Special environments"
            ]
        }
    
    def toggle(self):
        self.active = not self.active
    
    def close(self):
        self.active = False
    
    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_h:
                self.close()
    
    def draw(self, screen):
        if not self.active:
            return
        
        # Create semi-transparent overlay
        overlay = pygame.Surface((1024, 768))
        overlay.fill((0, 0, 0))
        overlay.set_alpha(180)
        screen.blit(overlay, (0, 0))
        
        # Main tutorial box
        tutorial_box = pygame.Surface((900, 650))
        tutorial_box.fill((30, 30, 50))
        screen.blit(tutorial_box, (62, 59))
        
        # Border
        pygame.draw.rect(screen, (255, 255, 255), (62, 59, 900, 650), 3)
        
        # Title
        title = self.title_font.render("🦆 DUCK'S QUEST - TUTORIAL GUIDE 🦆", True, (255, 255, 100))
        title_rect = title.get_rect(center=(512, 90))
        screen.blit(title, title_rect)
        
        # Subtitle
        subtitle = self.font.render("Press H anytime to open/close this menu | Press ESC to close", True, (200, 200, 200))
        subtitle_rect = subtitle.get_rect(center=(512, 115))
        screen.blit(subtitle, subtitle_rect)
        
        # Draw tutorial sections in columns
        y_start = 150
        col_width = 280
        sections = list(self.tutorial_content.items())
        
        for i, (section_title, content) in enumerate(sections):
            col = i % 3
            row = i // 3
            
            x = 80 + (col * col_width)
            y = y_start + (row * 320)
            
            # Section title
            section_surface = self.font.render(section_title, True, (100, 255, 100))
            screen.blit(section_surface, (x, y))
            
            # Section content
            content_y = y + 30
            for line in content:
                if line.startswith("  "):  # Indented line
                    line_surface = self.small_font.render(line, True, (180, 180, 180))
                    screen.blit(line_surface, (x + 10, content_y))
                else:
                    line_surface = self.small_font.render(line, True, (220, 220, 220))
                    screen.blit(line_surface, (x, content_y))
                content_y += 22
        
        # Footer
        footer = self.font.render("Good luck on your adventure, brave duck! 🗝️", True, (255, 255, 100))
        footer_rect = footer.get_rect(center=(512, 680))
        screen.blit(footer, footer_rect)
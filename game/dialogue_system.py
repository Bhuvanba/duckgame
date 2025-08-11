import pygame

class DialogueSystem:
    def __init__(self):
        self.active = False
        self.current_dialogue = []
        self.current_index = 0
        self.character = None
        self.font = pygame.font.Font(None, 28)
        self.small_font = pygame.font.Font(None, 20)
        
    def start_dialogue(self, dialogue_lines, character):
        self.active = True
        self.current_dialogue = dialogue_lines
        self.current_index = 0
        self.character = character
        
    def next_line(self):
        self.current_index += 1
        if self.current_index >= len(self.current_dialogue):
            self.end_dialogue()
            
    def end_dialogue(self):
        self.active = False
        self.current_dialogue = []
        self.current_index = 0
        self.character = None
        
    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE or event.key == pygame.K_RETURN:
                self.next_line()
                
    def update(self):
        pass
        
    def draw(self, screen):
        if not self.active or not self.current_dialogue:
            return
            
        # Draw dialogue box
        dialogue_box = pygame.Surface((700, 150))
        dialogue_box.fill((30, 30, 30))
        dialogue_box.set_alpha(220)
        screen.blit(dialogue_box, (162, 500))
        
        # Draw border
        pygame.draw.rect(screen, (255, 255, 255), (162, 500, 700, 150), 3)
        
        # Draw character name if available
        if self.character:
            name_text = self.font.render(self.character.name, True, (255, 215, 0))
            screen.blit(name_text, (180, 510))
            
        # Draw current dialogue line
        if self.current_index < len(self.current_dialogue):
            current_line = self.current_dialogue[self.current_index]
            
            # Word wrap the dialogue
            words = current_line.split(' ')
            lines = []
            current_line_words = []
            
            for word in words:
                test_line = ' '.join(current_line_words + [word])
                if self.font.size(test_line)[0] < 650:
                    current_line_words.append(word)
                else:
                    if current_line_words:
                        lines.append(' '.join(current_line_words))
                    current_line_words = [word]
                    
            if current_line_words:
                lines.append(' '.join(current_line_words))
                
            # Draw the wrapped lines
            for i, line in enumerate(lines[:3]):  # Max 3 lines
                text_surface = self.font.render(line, True, (255, 255, 255))
                screen.blit(text_surface, (180, 540 + i * 30))
                
        # Draw continue prompt
        prompt_text = self.small_font.render("Press SPACE to continue...", True, (200, 200, 200))
        screen.blit(prompt_text, (180, 620))
import pygame
from enum import Enum

class QuestType(Enum):
    HELP_FRIEND = "help_friend"
    DEFEAT_ENEMY = "defeat_enemy"
    COLLECT_ITEMS = "collect_items"
    ESCORT = "escort"
    PUZZLE = "puzzle"

class QuestStatus(Enum):
    AVAILABLE = "available"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"

class Quest:
    def __init__(self, quest_id, title, description, quest_type, requirements, rewards):
        self.quest_id = quest_id
        self.title = title
        self.description = description
        self.quest_type = quest_type
        self.requirements = requirements  # What needs to be done
        self.rewards = rewards  # What player gets (including keys)
        self.status = QuestStatus.AVAILABLE
        self.progress = 0
        self.max_progress = requirements.get('amount', 1)
        
    def update_progress(self, amount=1):
        self.progress += amount
        if self.progress >= self.max_progress:
            self.status = QuestStatus.COMPLETED
            return True
        return False
    
    def is_completed(self):
        return self.status == QuestStatus.COMPLETED

class QuestManager:
    def __init__(self):
        self.quests = {}
        self.active_quests = []
        self.completed_quests = []
        
    def add_quest(self, quest):
        self.quests[quest.quest_id] = quest
        
    def start_quest(self, quest_id):
        if quest_id in self.quests:
            quest = self.quests[quest_id]
            quest.status = QuestStatus.ACTIVE
            self.active_quests.append(quest)
            return True
        return False
    
    def complete_quest(self, quest_id, player):
        quest = self.quests.get(quest_id)
        if quest and quest.is_completed():
            # Give rewards
            for reward_type, reward_data in quest.rewards.items():
                if reward_type == "key":
                    player.add_key(reward_data)
                elif reward_type == "experience":
                    player.gain_experience(reward_data)
                elif reward_type == "item":
                    player.inventory.add_item(reward_data['name'], reward_data['amount'])
            
            self.completed_quests.append(quest)
            if quest in self.active_quests:
                self.active_quests.remove(quest)
            return True
        return False
    
    def get_available_quests_for_level(self, level_number):
        available = []
        for quest in self.quests.values():
            if (quest.status == QuestStatus.AVAILABLE and 
                quest.requirements.get('level') == level_number):
                available.append(quest)
        return available
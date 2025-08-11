from enum import Enum
import random

class AbilityType(Enum):
    ATTACK = "attack"
    HEAL = "heal"
    BUFF = "buff"
    DEBUFF = "debuff"
    SPECIAL = "special"

class SpecialAbility(Enum):
    DASH = "dash"
    HEAL = "heal"
    SHIELD = "shield"
    FLIGHT = "flight"
    STEALTH = "stealth"

class Ability:
    def __init__(self, name, ability_type, mana_cost, description, 
                 damage=0, heal_amount=0, buff_stats=None, debuff_stats=None,
                 area_effect=False, dodge_chance=0, duration=0):
        self.name = name
        self.ability_type = ability_type
        self.mana_cost = mana_cost
        self.description = description
        self.damage = damage
        self.heal_amount = heal_amount
        self.buff_stats = buff_stats or {}
        self.debuff_stats = debuff_stats or {}
        self.area_effect = area_effect
        self.dodge_chance = dodge_chance
        self.duration = duration
        
    def use(self, caster, target=None):
        result = {"message": f"{caster.name if hasattr(caster, 'name') else 'Duck'} uses {self.name}!"}
        
        if self.ability_type == AbilityType.ATTACK:
            if target:
                damage = self.damage + random.randint(-3, 3)
                result["damage"] = damage
                result["message"] += f" Deals {damage} damage!"
                
        elif self.ability_type == AbilityType.HEAL:
            heal = self.heal_amount + random.randint(-5, 5)
            caster.health = min(caster.max_health, caster.health + heal)
            result["message"] += f" Heals for {heal} HP!"
            
        elif self.ability_type == AbilityType.SPECIAL:
            if self.dodge_chance > 0:
                result["dodge_chance"] = self.dodge_chance
                result["message"] += f" Increases dodge chance by {self.dodge_chance}%!"
        
        return result
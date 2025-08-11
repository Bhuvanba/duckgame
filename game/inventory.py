class Item:
    def __init__(self, name, item_type, value=0, description="", consumable=True):
        self.name = name
        self.item_type = item_type  # "potion", "key", "equipment", "misc"
        self.value = value
        self.description = description
        self.consumable = consumable
        
    def use(self, player):
        if self.item_type == "potion":
            if "health" in self.name.lower():
                player.health = min(player.max_health, player.health + self.value)
                return f"Restored {self.value} health!"
            elif "mana" in self.name.lower():
                player.inventory.mana = min(player.inventory.max_mana, player.inventory.mana + self.value)
                return f"Restored {self.value} mana!"
        return f"Used {self.name}"

class Inventory:
    def __init__(self):
        self.items = {}
        self.max_capacity = 20
        self.mana = 50
        self.max_mana = 50
        
        # Starting items
        self.add_item(Item("Health Potion", "potion", 25, "Restores 25 HP"))
        self.add_item(Item("Mana Potion", "potion", 20, "Restores 20 MP"))
        
    def add_item(self, item, quantity=1):
        if item.name in self.items:
            self.items[item.name]["quantity"] += quantity
        else:
            self.items[item.name] = {"item": item, "quantity": quantity}
            
    def remove_item(self, item_name, quantity=1):
        if item_name in self.items:
            self.items[item_name]["quantity"] -= quantity
            if self.items[item_name]["quantity"] <= 0:
                del self.items[item_name]
                
    def use_item(self, item_name, player):
        if item_name in self.items:
            item = self.items[item_name]["item"]
            result = item.use(player)
            if item.consumable:
                self.remove_item(item_name)
            return result
        return "Item not found!"
        
    def get_items_by_type(self, item_type):
        return {name: data for name, data in self.items.items() 
                if data["item"].item_type == item_type}
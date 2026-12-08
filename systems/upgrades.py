import pygame

class UpgradeManager:
    def __init__(self):
        self.upgrades = {
            "scanner": {"cost": 4, "purchased": False},
            "speed 1": {"cost": 1, "purchased": False},
            "speed 2": {"cost": 2, "purchased": False},
            "speed 3": {"cost": 3, "purchased": False},
            "capacity 1": {"cost": 1, "purchased": False},
            "capacity 2": {"cost": 2, "purchased": False},
            "capacity 3": {"cost": 3, "purchased": False}
        }

    def can_purchase(self, name, stars):
        if self.upgrades[name]["purchased"] != False & stars >= self.upgrades[name]["cost"]:
            if "speed" in name:
                if name == "speed 1":
                    return True
                elif name == "speed 2":
                    if self.upgrades["speed 1"]["purchased"] == True:
                        return True
                    else:
                        return False
                elif name == "speed 3":
                    if self.upgrades["speed 1"]["purchased"] == True & self.upgrades["speed 2"]["purchased"] == True:
                        return True
                    else:
                        return False
            elif "capacity" in name:
                if name == "capacity 1":
                    return True
                elif name == "capacity 2":
                    if self.upgrades["capacity 1"]["purchased"] == True:
                        return True
                    else:
                        return False
                elif name == "capacity 3":
                    if self.upgrades["capacity 1"]["purchased"] == True & self.upgrades["capacity 2"]["purchased"] == True:
                        return True
                    else:
                        return False
            else:
                return True
        return False

    def make_purchase(self, name, game, player):
        if not self.can_purchase(name, game.stars_collected):
            return False

        game.stars_collected -= self.upgrades[name]["cost"]
        self.upgrades[name]["purchased"] = True

        if name == "speed 1":
            player.speed = 250
        elif name == "speed 2":
            player.speed = 350
        elif name == "speed 3":
            player.speed = 500

        if name == "capacity 1":
            player.capacity = 2
        elif name == "capacity 2":
            player.capacity = 3
        elif name == "capacity 3":
            player.capacity = 4

        return True
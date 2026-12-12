import pygame

class Minimap:
    def __init__(self, map, creature_map):
        self.map = map
        self.mm_creatures = creature_map
        self.active = False

    def draw(self, screen, creatures, has_scanner):
        rect = self.map.get_rect(center=screen.get_rect().center)
        if self.active:
            screen.blit(self.map, rect)
            for creature in creatures:
                if creature.lost == True:
                    if has_scanner:
                        screen.blit(self.mm_creatures[creature][1], rect)
                    else:
                        screen.blit(self.mm_creatures[creature][0], rect)
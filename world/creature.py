import pygame

class Creature:
    def __init__(self, x, y, img, color):
        self.x = x
        self.y = y
        self.lost = True
        self.home = False
        self.color = color

        self.img = img
        self.rect = img.get_rect(center=(self.x, self.y))

    def check_planet(self, planet):
        return self.color == planet.color

    def draw(self, screen, camera):
        if self.lost:
            screen.blit(self.img, camera.apply((self.x - self.img.get_width() // 2, self.y  - self.img.get_height() // 2)))
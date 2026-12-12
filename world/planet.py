import pygame

class Planet:
    def __init__(self, x, y, img, color):
        self.x = x
        self.y = y
        self.img = img
        self.rect = img.get_rect(center=(self.x, self.y))
        self.color = color

    def draw(self, screen, camera):
        screen.blit(self.img, camera.apply((self.x - self.img.get_width() // 2, self.y  - self.img.get_height() // 2)))
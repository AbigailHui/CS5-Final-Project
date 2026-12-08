import pygame

class Creature:
    def __init__(self, x, y, img):
        self.x = x
        self.y = y

        self.img = img
        self.rect = img.get_rect(topleft=(x, y))

    def update(self, player):
        self.rect = self.img.get_rect(topleft=(self.x, self.y))
        if self.rect.colliderect(player.rect):
            return True

    def draw(self, screen, camera):
        screen.blit(self.img, camera.apply((self.x - self.img.get_width() // 2, self.y  - self.img.get_height() // 2)))
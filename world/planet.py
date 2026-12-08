import pygame

class Planet:
    def __init__(self, x, y, img):
        self.x = x
        self.y = y
        self.img = img
        return

    def update(self, player):
        if self.rect.colliderect(player.rect):
            return True

    def draw(self, screen, camera):
        screen.blit(self.img, camera.apply((self.x - self.img.get_width() // 2, self.y  - self.img.get_height() // 2)))
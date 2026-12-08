import pygame
import random
import math
from world.star import Star
from world.background import Background

class World:
    def __init__(self, width, height, assets):
        # world is a box with (0, 0) at the top left corner and (width, height) in the bottom right corner
        self.width = width
        self.height = height
        self.planets = []
        self.creatures = []
        self.stars = []
        self.generate_stars(30, assets.get_elem("star"))
        self.backgrounds = [
            Background([assets.get_background("distant")], 0.5),
            Background([assets.get_background("middle")], 0.8),
            Background([assets.get_background("close")], 1)
        ]

    def generate_stars(self, num, image):
        for i in range(0, num):
            x, y = self.generate_starposition(image, self.stars)
            self.stars.append(Star(x, y, image))

    def generate_starposition(self, img, existing_stars):
        while True:
            x = random.randint(0, self.width - img.get_width())
            y = random.randint(0, self.height - img.get_height())

            valid = True

            for objlist in [self.planets, self.creatures, existing_stars]:
                for obj in objlist:
                    if math.hypot(x-obj.x, y-obj.y) < max(math.hypot(obj.img.get_width(), obj.img.get_height()), math.hypot(img.get_width(), img.get_height())):
                        valid = False
                        break
            if valid:
                return x, y

    def draw(self, screen, camera):
        camera_rect = pygame.Rect(camera.x, camera.y, screen.get_width(), screen.get_height())
        for background in self.backgrounds:
            background.draw(screen, camera)
        for list in [self.creatures, self.planets, self.stars]:
            for elem in list:
                if camera_rect.colliderect(elem.rect):
                    elem.draw(screen, camera)
    
import pygame
import random

class Background:
    def __init__(self, images, parallax):
        # images should be a list of images which all have the same width and height
        self.imgs = images

        self.tile_width = images[0].get_width()
        self.tile_height = images[0].get_height()

        self.parallax = parallax

    def draw(self, screen, camera):
        screen_width, screen_height = screen.get_size()
        offset_x = int(-camera.x * self.parallax % self.tile_width)
        offset_y = int(-camera.y * self.parallax % self.tile_height)
        for x in range(offset_x - self.tile_width, screen_width, self.tile_width):
            for y in range(offset_y - self.tile_height, screen_height, self.tile_height):
                screen.blit(self.imgs[random.randint(0, len(self.imgs)-1)], (x, y))
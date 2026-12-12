import pygame
import random
import math

class Asteroid:
    def __init__(self, x, y, speed, angle, img):
        self.x = x
        self.y = y
        self.speed = speed
        self.angle = angle
        self.img = img
        self.rect = img.get_rect(center=(self.x, self.y))

    def update(self, dt):
        # self.img = pygame.transform.rotate(self.img, random.randint(-2, 2))
        self.x += math.cos(self.angle) * self.speed * dt
        self.y += math.sin(self.angle) * self.speed * dt
        self.rect.center = (self.x, self.y)

    def bounce(self, world_width, world_height):
        radius = self.rect.width / 2

        if self.x - radius < 0:
            self.x = radius
            self.angle = math.pi - self.angle
        elif self.x + radius > world_width:
            self.x = world_width - radius
            self.angle = math.pi - self.angle

        if self.y - radius < 0:
            self.y = radius
            self.angle = -self.angle
        elif self.y + radius > world_height:
            self.y = world_height - radius
            self.angle = -self.angle

    def bump(self, obj):
        dx = self.x - obj.x
        dy = self.y - obj.y
        self.angle = math.atan2(dy, dx)

    def draw(self, screen, camera):
        screen.blit(self.img, camera.apply(self.rect.topleft))
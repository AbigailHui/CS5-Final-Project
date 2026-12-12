import pygame
import random
import math
from world.star import Star
from world.asteroid import Asteroid
from world.background import Background
from world.creature import Creature
from world.planet import Planet

class World:
    def __init__(self, width, height, assets):
        # world is a box with (0, 0) at the top left corner and (width, height) in the bottom right corner
        self.width = width
        self.height = height
        self.planets = [
                            Planet(2100, 1500, assets.get_elem("planet_green"), "green"),
                            Planet(1500, 7700, assets.get_elem("planet_red"), "red"),
                            Planet(3000, 3250, assets.get_elem("planet_purple"), "purple"),
                            Planet(9100, 3250, assets.get_elem("planet_white"), "white"),
                            Planet(8500, 4500, assets.get_elem("planet_pink"), "pink"),
                            Planet(8750, 7200, assets.get_elem("planet_blue"), "blue")
                        ]
        self.creatures = [
                            Creature(8000, 7500, assets.get_elem("slug"), "green"),
                            Creature(2000, 5000, assets.get_elem("slug"), "green"),
                            Creature(9500, 9000, assets.get_elem("fire"), "red"),
                            Creature(5250, 4250, assets.get_elem("fire"), "red"),
                            Creature(4500, 7750, assets.get_elem("puddle"), "blue"),
                            Creature(500, 1500, assets.get_elem("puddle"), "blue"),
                            Creature(3500, 7250, assets.get_elem("butterfly"), "pink"),
                            Creature(9000, 3500, assets.get_elem("butterfly"), "pink"),
                            Creature(2000, 7500, assets.get_elem("cloud"), "white"),
                            Creature(9250, 500, assets.get_elem("cloud"), "white"),
                            Creature(2100, 6000, assets.get_elem("gem"), "purple")
                        ]
        self.stars = []
        self.generate_stars(30, assets.get_elem("star"))
        self.asteroids = []
        self.generate_asteroids(30, assets.get_elem("asteroid"))
        self.backgrounds = [
            Background([assets.get_background("distant")], 0.5),
            Background([assets.get_background("middle")], 0.8),
            Background([assets.get_background("close")], 1)
        ]

    def generate_stars(self, num, image):
        for i in range(0, num):
            x, y = self.generate_starposition(image, self.stars)
            self.stars.append(Star(x, y, image))

    def generate_asteroids(self, num, image):
        for i in range(0, num):
            x, y = random.randint(0, self.width), random.randint(0, self.height)
            speed = random.randint(200, 700)
            angle = random.randint(0, 360)
            self.asteroids.append(Asteroid(x, y, speed, angle, image))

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

    def update(self, dt):
        for asteroid in self.asteroids:
            asteroid.update(dt)
            asteroid.bounce(self.width, self.height)

    def click(self, pos, player):
        for creature in self.creatures:
            if math.hypot(player.x - creature.x, player.y - creature.y) <= 200: # 200 is the maximum distance the player can be from the creature to interact with it
                if creature.rect.collidepoint(pos):
                    if player.pick_up(creature):
                        print("picked up creature") # should become UI notification
                    else:
                        print("your ship is full!") # should become UI notification
        for planet in self.planets:
            if math.hypot(player.x - planet.x, player.y - planet.y) <= 500:
                if planet.rect.collidepoint(pos):
                    dropped_creatures = player.drop_off(planet)
                    if dropped_creatures != 0:
                        print("dropped off " + str(dropped_creatures) + " creatures!") # should become UI notification
                    else:
                        print("this planet is not the home of any of your passengers!")

    def draw(self, screen, camera):
        camera_rect = pygame.Rect(camera.x, camera.y, screen.get_width(), screen.get_height())
        for background in self.backgrounds:
            background.draw(screen, camera)
        for list in [self.creatures, self.planets, self.stars, self.asteroids]:
            for elem in list:
                if camera_rect.colliderect(elem.rect):
                    elem.draw(screen, camera)
    
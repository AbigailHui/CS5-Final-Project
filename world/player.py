import pygame
import math

class Player:
    def __init__(self, x, y, speed, img, passenger_imgs, world_width, world_height):
        self.x = x
        self.y = y # world coordinates
        self.speed = speed
        self.capacity = 1
        self.passengers = []
        self.passenger_imgs = passenger_imgs # passenger_imgs is a list of dictionaries where the dictionary keys are colors ("green", "blue", etc) and the values are images. The first dictionary is the different color variations for the first passenger, the second dictionary is for the second passenger, etc.

        self.bump_x = 0
        self.bump_y = 0
        self.bump_friction = 7

        self.img = img
        self.current_img = img
        self.rect = self.current_img.get_rect(topleft=(self.x - self.current_img.get_width() // 2, self.y  - self.current_img.get_height() // 2))
        self.facing = "up"
        self.DIRECTIONS = {"up": 0, "left": 90, "down": 180, "right": -90}
        self.last_pressed = pygame.K_w

        self.world_width = world_width
        self.world_height = world_height

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if (self.bump_x == 0) and (self.bump_y == 0):
            if keys[pygame.K_w]:
                self.y -= self.speed * dt
            if keys[pygame.K_s]:
                self.y += self.speed * dt
            if keys[pygame.K_a]:
                self.x -= self.speed * dt
            if keys[pygame.K_d]:
                self.x += self.speed * dt

        self.x += self.bump_x * dt
        self.y += self.bump_y * dt
        self.bump_x *= math.exp(-self.bump_friction * dt)
        self.bump_y *= math.exp(-self.bump_friction * dt)
        if abs(self.bump_x) < 1 and abs(self.bump_y) < 1:
            self.bump_x = 0
            self.bump_y = 0

        self.update_facing({pygame.K_w: keys[pygame.K_w], pygame.K_a: keys[pygame.K_a], pygame.K_s: keys[pygame.K_s], pygame.K_d: keys[pygame.K_d]})

        self.x = max(self.current_img.get_width()/2, min(self.x, self.world_width - self.current_img.get_width()/2))
        self.y = max(self.current_img.get_height()/2, min(self.y, self.world_height - self.current_img.get_height()/2))
        self.rect.center = (self.x, self.y)

    def update_facing(self, movement):
        # Prefer the most recently pressed key if it's still held.
        if movement[self.last_pressed]:
            self.facing = {pygame.K_w: "up", pygame.K_a: "left", pygame.K_s: "down", pygame.K_d: "right"}[self.last_pressed]
        elif any(movement.values()):
            if movement[pygame.K_w]:
                self.facing = "up"
            elif movement[pygame.K_s]:
                self.facing = "down"
            elif movement[pygame.K_a]:
                self.facing = "left"
            elif movement[pygame.K_d]:
                self.facing = "right"

        self.current_img = pygame.transform.rotate(self.img, self.DIRECTIONS[self.facing])

    def check_collisions(self, obj):
         if self.rect.colliderect(obj.rect):
            return True

    def bump(self, obj):
        dx = self.x - obj.x
        dy = self.y - obj.y
        distance = math.hypot(dx, dy)
        min_distance = (math.hypot(self.current_img.get_width(), self.current_img.get_height()) // 2) + (math.hypot(obj.img.get_width(), obj.img.get_height()) // 2)

        if distance != 0:
            dx /= distance
            dy /= distance
        else:
            dx, dy = 1, 0

        self.bump_x += dx / distance * self.speed * 200
        self.bump_y += dy / distance * self.speed * 200

    def pick_up(self, creature):
        if creature.lost:
            if len(self.passengers) < self.capacity:
                self.passengers.append(creature)
                creature.lost = False
                return True

    def drop_off(self, planet):
        dropped_off = 0
        for passenger in self.passengers[:]:
            if passenger.color == planet.color:
                passenger.home = True
                self.passengers.remove(passenger)
                dropped_off += 1
        return dropped_off

    def draw(self, screen, camera):
        screen.blit(self.current_img, camera.apply((self.x - self.current_img.get_width() // 2, self.y  - self.current_img.get_height() // 2)))
        for i in range(0, len(self.passengers)):
            passenger_image = self.passenger_imgs[i][self.passengers[i].color]
            if self.facing == "left":
                passenger_image = pygame.transform.rotate(passenger_image, 90)
            elif self.facing == "down":
                passenger_image = pygame.transform.rotate(passenger_image, 180)
            elif self.facing == "right":
                passenger_image = pygame.transform.rotate(passenger_image, -90)
            screen.blit(passenger_image, camera.apply((self.x - self.current_img.get_width() // 2, self.y  - self.current_img.get_height() // 2)))
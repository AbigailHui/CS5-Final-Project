import pygame

class Player:
    def __init__(self, x, y, speed, img, world_width, world_height):
        self.x = x
        self.y = y # world coordinates
        self.speed = speed
        self.capacity = 1

        self.img = img
        self.current_img = img
        self.rect = self.current_img.get_rect(topleft=(self.x, self.y))
        self.facing = "up"
        self.DIRECTIONS = {"up": 0, "left": 90, "down": 180, "right": -90}
        self.last_pressed = pygame.K_w

        self.world_width = world_width
        self.world_height = world_height

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.y -= self.speed * dt
        if keys[pygame.K_s]:
            self.y += self.speed * dt
        if keys[pygame.K_a]:
            self.x -= self.speed * dt
        if keys[pygame.K_d]:
            self.x += self.speed * dt

        self.update_facing({pygame.K_w: keys[pygame.K_w], pygame.K_a: keys[pygame.K_a], pygame.K_s: keys[pygame.K_s], pygame.K_d: keys[pygame.K_d]})

        self.x = max(self.current_img.get_width()/2, min(self.x, self.world_width - self.current_img.get_width()/2))
        self.y = max(self.current_img.get_height()/2, min(self.y, self.world_height - self.current_img.get_height()/2))
        self.rect = self.current_img.get_rect(topleft=(self.x, self.y))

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

    def draw(self, screen, camera):
        screen.blit(self.current_img, camera.apply((self.x - self.current_img.get_width() // 2, self.y  - self.current_img.get_height() // 2)))
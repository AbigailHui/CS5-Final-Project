import pygame

class Camera:
    def __init__(self, width, height, world_width, world_height):
        self.width = width #screen width
        self.height = height # screen height
        self.x = 0 # top left corner x
        self.y = 0 # top left corner y
        self.world_width = world_width
        self.world_height = world_height

    def update(self, player):
        # centered on player
        self.x = player.x - self.width // 2
        self.y = player.y - self.height // 2

        self.x = max(0, min(self.x, self.world_width - self.width))
        self.y = max(0, min(self.y,self.world_height - self.height))

    def apply(self, world_position):
        return (world_position[0] - self.x, world_position[1] - self.y)

    def screen_to_world(self, position):
        mouse_x, mouse_y = position

        world_x = mouse_x + self.x
        world_y = mouse_y + self.y

        return world_x, world_y
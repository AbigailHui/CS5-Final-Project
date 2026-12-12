import pygame

from world.world import World
from world.camera import Camera
from world.player import Player

from ui.hud import HUD
from ui.dialogue_manager import DialogueManager

from systems.asset_manager import AssetManager
from systems.audio_manager import AudioManager
from systems.upgrades import UpgradeManager

class Game:
    def __init__(self):

        self.screen_width = pygame.display.Info().current_w * 0.9
        self.screen_height = pygame.display.Info().current_h * 0.9
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height), pygame.RESIZABLE)
        pygame.display.set_caption("Best Game Ever")

        self.clock = pygame.time.Clock()
        self.FPS = 60
        self.dt = 0
        self.star_bank = 0
        self.mode = "player"

        self.assets = AssetManager()
        self.audio = AudioManager()
        self.load_assets()
        passenger_imgs = [{"green" : self.assets.get_elem("green1"), "blue" : self.assets.get_elem("blue1"), "pink" : self.assets.get_elem("pink1"), "red" : self.assets.get_elem("red1"), "white" : self.assets.get_elem("white1"), "purple" : self.assets.get_elem("purple1")},
                          {"green" : self.assets.get_elem("green2"), "blue" : self.assets.get_elem("blue2"), "pink" : self.assets.get_elem("pink2"), "red" : self.assets.get_elem("red2"), "white" : self.assets.get_elem("white2"), "purple" : self.assets.get_elem("purple2")},
                          {"green" : self.assets.get_elem("green3"), "blue" : self.assets.get_elem("blue3"), "pink" : self.assets.get_elem("pink3"), "red" : self.assets.get_elem("red3"), "white" : self.assets.get_elem("white3"), "purple" : self.assets.get_elem("purple3")},
                          {"green" : self.assets.get_elem("green4"), "blue" : self.assets.get_elem("blue4"), "pink" : self.assets.get_elem("pink4"), "red" : self.assets.get_elem("red4"), "white" : self.assets.get_elem("white4"), "purple" : self.assets.get_elem("purple4")}]
        
        self.world = World(10000, 10000, self.assets)
        self.player = Player(5000, 9800, 200, self.assets.get_elem("ufo"), passenger_imgs, 10000, 10000)
        self.camera = Camera(self.screen_width, self.screen_height, 10000, 10000)
        
        self.upgrades = UpgradeManager()
        self.hud = HUD(self.screen, self.assets, self.upgrades, self.world.creatures)
        self.dialogue = DialogueManager()

        self.running = True

    def load_assets(self):
        """
        self.assets.load_audio("theme1", "theme.ogg")
        self.assets.load_audio("pickup", "pickup.wav")
        self.assets.load_audio("delivery_right", "delivery_right.wav")
        self.assets.load_audio("delivery_wrong", "delivery_wrong.wav")
        
        self.assets.load_sprite("poptart_shock", "poptart_shock.png")
        self.assets.load_sprite("poptart_happy", "poptart_happy.png")
        self.assets.load_sprite("poptart_excited", "poptart_excited.png")
        self.assets.load_sprite("poptart_worry", "poptart_worry.png")
        self.assets.load_sprite("poptart_embarrassed", "poptart_embarrassed.png")
        self.assets.load_sprite("fortytwo_yell", "fortytwo_yell.png")
        self.assets.load_sprite("fortytwo_happy", "fortytwo_happy.png")
        self.assets.load_sprite("fortytwo_excited", "fortytwo_excited.png")
        self.assets.load_sprite("fortytwo_worry", "fortytwo_worry.png")
        self.assets.load_sprite("fortytwo_embarrassed", "fortytwo_embarrassed.png")
        """

        self.assets.load_elem("asteroid", "asteroid.png")

        self.assets.load_elem("slug", "slug.png")
        self.assets.load_elem("puddle", "puddle.png")
        self.assets.load_elem("fire", "fire.png")
        self.assets.load_elem("cloud", "cloud.png")
        self.assets.load_elem("gem", "gem.png")
        self.assets.load_elem("butterfly", "butterfly.png")

        self.assets.load_elem("planet_green", "planet_green.png")
        self.assets.load_elem("planet_blue", "planet_blue.png")
        self.assets.load_elem("planet_red", "planet_red.png")
        self.assets.load_elem("planet_purple", "planet_purple.png")
        self.assets.load_elem("planet_pink", "planet_pink.png")
        self.assets.load_elem("planet_white", "planet_white.png")

        self.assets.load_elem("ufo", "ufo.png")
        self.assets.load_elem("star", "star.png")
        self.assets.load_elem("green1", "green1.png")
        self.assets.load_elem("blue1", "blue1.png")
        self.assets.load_elem("pink1", "pink1.png")
        self.assets.load_elem("purple1", "purple1.png")
        self.assets.load_elem("red1", "red1.png")
        self.assets.load_elem("white1", "white1.png")
        self.assets.load_elem("green2", "green2.png")
        self.assets.load_elem("blue2", "blue2.png")
        self.assets.load_elem("pink2", "pink2.png")
        self.assets.load_elem("purple2", "purple2.png")
        self.assets.load_elem("red2", "red2.png")
        self.assets.load_elem("white2", "white2.png")
        self.assets.load_elem("green3", "green3.png")
        self.assets.load_elem("blue3", "blue3.png")
        self.assets.load_elem("pink3", "pink3.png")
        self.assets.load_elem("purple3", "purple3.png")
        self.assets.load_elem("red3", "red3.png")
        self.assets.load_elem("white3", "white3.png")
        self.assets.load_elem("green4", "green4.png")
        self.assets.load_elem("blue4", "blue4.png")
        self.assets.load_elem("pink4", "pink4.png")
        self.assets.load_elem("purple4", "purple4.png")
        self.assets.load_elem("red4", "red4.png")
        self.assets.load_elem("white4", "white4.png")

        self.assets.load_background("close", "close_stars.png")
        self.assets.load_background("middle", "nebula.png")
        self.assets.load_background("distant", "far_stars.png")

        self.assets.load_ui("minimap", "minimap.png")
        self.assets.load_ui("green1_mm_grey", "green1_mm_grey.png")
        self.assets.load_ui("green1_mm_color", "green1_mm_color.png")
        self.assets.load_ui("green2_mm_grey", "green2_mm_grey.png")
        self.assets.load_ui("green2_mm_color", "green2_mm_color.png")
        self.assets.load_ui("blue1_mm_grey", "blue1_mm_grey.png")
        self.assets.load_ui("blue1_mm_color", "blue1_mm_color.png")
        self.assets.load_ui("blue2_mm_grey", "blue2_mm_grey.png")
        self.assets.load_ui("blue2_mm_color", "blue2_mm_color.png")
        self.assets.load_ui("red1_mm_grey", "red1_mm_grey.png")
        self.assets.load_ui("red1_mm_color", "red1_mm_color.png")
        self.assets.load_ui("red2_mm_grey", "red2_mm_grey.png")
        self.assets.load_ui("red2_mm_color", "red2_mm_color.png")
        self.assets.load_ui("pink1_mm_grey", "pink1_mm_grey.png")
        self.assets.load_ui("pink1_mm_color", "pink1_mm_color.png")
        self.assets.load_ui("pink2_mm_grey", "pink2_mm_grey.png")
        self.assets.load_ui("pink2_mm_color", "pink2_mm_color.png")
        self.assets.load_ui("white1_mm_grey", "white1_mm_grey.png")
        self.assets.load_ui("white1_mm_color", "white1_mm_color.png")
        self.assets.load_ui("white2_mm_grey", "white2_mm_grey.png")
        self.assets.load_ui("white2_mm_color", "white2_mm_color.png")
        self.assets.load_ui("purple1_mm_grey", "purple1_mm_grey.png")
        self.assets.load_ui("purple1_mm_color", "purple1_mm_color.png")

        self.assets.load_ui("star_icon", "star_icon.png")
        self.assets.load_font("starcounter", "PressStart2P.ttf", 32)

        self.assets.load_ui("scanner", "scanner_icon.png")
        self.assets.load_ui("speed1", "speed1_icon.png")
        self.assets.load_ui("speed2", "speed2_icon.png")
        self.assets.load_ui("speed3", "speed3_icon.png")
        self.assets.load_ui("capac1", "capacity1_icon.png")
        self.assets.load_ui("capac2", "capacity2_icon.png")
        self.assets.load_ui("capac3", "capacity3_icon.png")
        self.assets.load_font("upgrade_title", "PressStart2P.ttf", 48)
        self.assets.load_font("upgrade_description", "PressStart2P.ttf", 16)

        self.assets.load_ui("win", "win.png")

    def run(self):
        while self.running:
            if self.checkwin():
                self.win()
            else:
                self.update()

    def update(self):
        self.checkevents()
        self.draw()
        self.dt = self.clock.tick(self.FPS) / 1000

    def checkwin(self):
        for creature in self.world.creatures:
            if creature.home != True:
                return False
        return True

    def win(self):
        win = self.assets.get_ui("win")
        self.screen.blit(win, ((self.screen_width // 2) - (win.get_width() // 2), (self.screen_height // 2) - (win.get_height() // 2)))
        pygame.display.flip()
        for event in pygame.event.get():
            self.checkescape(event)

    def checkevents(self):
        for event in pygame.event.get():
            self.checkclick(event)
            self.checkescape(event)
        self.checkmovement()
        self.checkcollisions()

    def checkmovement(self):
        self.player.update(self.dt)
        self.camera.update(self.player)
        self.world.update(self.dt)

    def checkcollisions(self):
        for star in self.world.stars:
            if self.player.check_collisions(star) and star.active == True:
                star.active = False
                self.star_bank += 1
        for planet in self.world.planets:
            if self.player.check_collisions(planet):
                self.player.bump(planet)
        for creature in self.world.creatures:
            if creature.lost == True:
                if self.player.check_collisions(creature):
                    self.player.bump(creature)
        for asteroid in self.world.asteroids:
            if self.player.check_collisions(asteroid):
                self.player.bump(asteroid)
                asteroid.bump(self.player)

    def checkclick(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.hud.upgrade_menu.active:
                    upgrade_to_buy = self.hud.upgrade_menu.click(event.pos, self.star_bank)
                    if upgrade_to_buy != None:
                        self.upgrades.make_purchase(upgrade_to_buy, self, self.player)
                else:
                    self.world.click(self.camera.screen_to_world(event.pos), self.player)

    def checkescape(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self.quit()
            if event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT:
                self.mode = "grutor"
                self.upgrades.upgrades["speed 1"]["purchased"] = True
                self.upgrades.upgrades["speed 2"]["purchased"] = True
                self.upgrades.upgrades["speed 3"]["purchased"] = True
                self.player.speed = 500
                self.upgrades.upgrades["capacity 1"]["purchased"] = True
                self.upgrades.upgrades["capacity 2"]["purchased"] = True
                self.upgrades.upgrades["capacity 3"]["purchased"] = True
                self.player.capacity = 4
                self.upgrades.upgrades["scanner"]["purchased"] = True
            if event.key in (pygame.K_4, pygame.K_2):
                keys = pygame.key.get_pressed()
                if keys[pygame.K_4] and keys[pygame.K_2]:
                    self.mode = "professor"
                    self.upgrades.upgrades["speed 1"]["purchased"] = True
                    self.upgrades.upgrades["speed 2"]["purchased"] = True
                    self.upgrades.upgrades["speed 3"]["purchased"] = True
                    self.player.speed = 500
                    self.upgrades.upgrades["capacity 1"]["purchased"] = True
                    self.upgrades.upgrades["capacity 2"]["purchased"] = True
                    self.upgrades.upgrades["capacity 3"]["purchased"] = True
                    self.player.capacity = 4
                    self.upgrades.upgrades["scanner"]["purchased"] = True
                    self.star_bank = 100
                    for i in range(len(self.world.creatures)):
                        creature = self.world.creatures[i]
                        creature.x = 5000 - (100 * len(self.world.creatures) // 2) + (100 * i)
                        creature.y = 9500
                        creature.rect = creature.img.get_rect(center=(creature.x, creature.y))
                    for i in range(len(self.world.planets)):
                        planet = self.world.planets[i]
                        planet.x = 5000 - (250 * len(self.world.planets) // 2) + (250 * i)
                        planet.y = 9000
                        planet.rect = planet.img.get_rect(center=(planet.x, planet.y))
            if event.key in (pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d):
                self.player. last_pressed = event.key
            if event.key == pygame.K_TAB:
                if self.hud.upgrade_menu.active == False:
                    self.hud.upgrade_menu.active = True
                else:
                    self.hud.upgrade_menu.active = False
            if event.key == pygame.K_m:
                if self.hud.minimap.active == False:
                    self.hud.minimap.active = True
                else:
                    self.hud.minimap.active = False

    def draw(self):
        self.screen.fill((0, 0, 0))
        self.world.draw(self.screen, self.camera)
        self.player.draw(self.screen, self.camera)
        self.hud.draw(self.screen, self.star_bank, self.world.creatures, self.upgrades.has_upgrade("scanner"))
        pygame.display.flip()

    def quit(self):
        self.running = False
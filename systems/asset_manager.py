from pathlib import Path
import pygame

class AssetManager:
    def __init__(self):
        self.BASE_DIR = Path(__file__).resolve().parent.parent
        self.ASSETS_DIR = self.BASE_DIR / "assets"
        self.IMG_DIR = self.ASSETS_DIR / "images"
        self.SPRITE_DIR = self.IMG_DIR / "sprites"
        self.ELEM_DIR = self.IMG_DIR / "elements"
        self.BG_DIR = self.IMG_DIR / "background"
        self.UI_DIR = self.IMG_DIR / "ui"
        self.AUDIO_DIR = self.ASSETS_DIR / "audio"
        self.FONT_DIR = self.ASSETS_DIR / "fonts"
        
        self.sprites = {}
        self.elements = {}
        self.backgrounds = {}
        self.ui = {}
        self.audio = {}
        self.fonts = {}
        self.scale = 3

    def load_image(self, name, filename, dir, alpha=True):
        path = dir / filename
        if alpha == True:
            original = pygame.image.load(path).convert_alpha()
        else:
            original = pygame.image.load(path)
        width, height = original.get_size()
        image = pygame.transform.scale(original, (width * self.scale, height * self.scale))

        if dir == self.SPRITE_DIR:
            self.sprites[name] = image
        elif dir == self.ELEM_DIR:
            self.elements[name] = image
        elif dir == self.BG_DIR:
            self.backgrounds[name] = image
        elif dir == self.UI_DIR:
            self.ui[name] = image

    def get_image(self, name):
        if name in self.sprites:
            return self.sprites[name]
        elif name in self.elements:
            return self.elements[name]
        elif name in self.backgrounds:
            return self.backgrounds[name]
        elif name in self.ui:
            return self.ui[name]
        else:
            return pygame.image.load(self.IMG_DIR / "notfound.png")

    def load_sprite(self, name, filename, alpha=True):
        path = self.SPRITE_DIR / filename
        if alpha == True:
            original = pygame.image.load(path).convert_alpha()
        else:
            original = pygame.image.load(path)
        width, height = original.get_size()
        image = pygame.transform.scale(original, (width * self.scale, height * self.scale))
        self.sprites[name] = image

    def get_sprite(self, name):
        try:
            return self.sprites[name]
        except:
            return pygame.image.load(self.IMG_DIR / "notfound.png")

    def load_elem(self, name, filename, alpha=True):
        path = self.ELEM_DIR / filename
        if alpha == True:
            original = pygame.image.load(path).convert_alpha()
        else:
            original = pygame.image.load(path)
        width, height = original.get_size()
        image = pygame.transform.scale(original, (width * self.scale, height * self.scale))
        self.elements[name] = image

    def get_elem(self, name):
        try:
            return self.elements[name]
        except:
            return pygame.image.load(self.IMG_DIR / "notfound.png")

    def load_background(self, name, filename, alpha=True):
        path = self.BG_DIR / filename
        if alpha == True:
            original = pygame.image.load(path).convert_alpha()
        else:
            original = pygame.image.load(path)
        width, height = original.get_size()
        image = pygame.transform.scale(original, (width * self.scale, height * self.scale))
        self.backgrounds[name] = image

    def get_background(self, name):
        try:
            return self.backgrounds[name]
        except:
            return pygame.image.load(self.IMG_DIR / "notfound.png")

    def load_ui(self, name, filename, alpha=True):
        path = self.UI_DIR / filename
        if alpha == True:
            original = pygame.image.load(path).convert_alpha()
        else:
            original = pygame.image.load(path)
        width, height = original.get_size()
        image = pygame.transform.scale(original, (width * self.scale, height * self.scale))
        self.ui[name] = image

    def get_ui(self, name):
        try:
            return self.ui[name]
        except:
            return pygame.image.load(self.IMG_DIR / "notfound.png")

    def load_audio(self, name, filename, alpha=True):
        path = self.AUDIO_DIR / filename
        if alpha == True:
            image = pygame.image.load(path).convert_alpha()
        else:
            image = pygame.image.load(path)
        self.audio[name] = image

    def get_audio(self, name):
        try:
            return self.audio[name]
        except:
            print("audio not found")

    def load_font(self, name, filename, size):
        path = self.FONT_DIR / filename
        font = pygame.font.Font(path, size)
        self.fonts[name] = font
    
    def get_font(self, name):
        try:
            return self.fonts[name]
        except:
            print("font not found")
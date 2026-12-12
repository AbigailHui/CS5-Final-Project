import pygame

class UpgradeMenu:
    def __init__(self, screen_size, assets, upgrades):
        self.upgrade_manager = upgrades
        self.current_upgrade = "scanner"
        self.carousel = ["scanner", "speed 1", "capacity 1"]
        self.active = False

        width, height = screen_size
        self.menu_width = int(width * 0.9)
        self.menu_height = int(height * 0.9)
        self.menu_x = (width - self.menu_width) // 2
        self.menu_y = (height - self.menu_height) // 2
        center_x = width // 2
        center_y = height // 2
        self.size = int(height * 0.09)

        self.left_arrow = Button(pygame.Rect(self.menu_x + int(self.menu_width * 0.1), center_y - self.size // 2, self.size, self.size), "transparent", "<", assets.get_font("starcounter"))
        self.right_arrow = Button(pygame.Rect(self.menu_x + self.menu_width - int(self.menu_width * 0.1) - self.size, center_y - self.size // 2, self.size, self.size), "transparent", ">", assets.get_font("starcounter"))
        self.purchase_button = Button(pygame.Rect(center_x - int(self.menu_width * 0.13), self.menu_y + int(self.menu_height * 0.80), int(self.menu_width * 0.26), int(self.menu_height * 0.10)), (120, 120, 120), "", assets.get_font("starcounter"))

        self.title_font = assets.get_font("upgrade_title")
        self.description_font = assets.get_font("upgrade_description")

        self.upgrade_icons = {
                                    "scanner": assets.get_ui("scanner"),
                                    "speed 1": assets.get_ui("speed1"),
                                    "speed 2": assets.get_ui("speed2"),
                                    "speed 3": assets.get_ui("speed3"),
                                    "capacity 1": assets.get_ui("capac1"),
                                    "capacity 2": assets.get_ui("capac2"),
                                    "capacity 3": assets.get_ui("capac3")
                            }
        text_surface_base = pygame.Surface((self.menu_width * 0.7, self.menu_height * 0.5), pygame.SRCALPHA)
        self.upgrade_titles = {
                                    "scanner": self.wrapped_text(text_surface_base, "Scanner", self.title_font),
                                    "speed 1": self.wrapped_text(text_surface_base, "Speed I", self.title_font),
                                    "speed 2": self.wrapped_text(text_surface_base, "Speed II", self.title_font),
                                    "speed 3": self.wrapped_text(text_surface_base, "Speed III", self.title_font),
                                    "capacity 1": self.wrapped_text(text_surface_base, "Capacity I", self.title_font),
                                    "capacity 2": self.wrapped_text(text_surface_base, "Capacity II", self.title_font),
                                    "capacity 3": self.wrapped_text(text_surface_base, "Capacity III", self.title_font)
                            }
        self.upgrade_descriptions = {
                                    "scanner": self.wrapped_text(text_surface_base, "Allows you to see the colors of the lost travellers on your minimap.", self.description_font),
                                    "speed 1": self.wrapped_text(text_surface_base, "Increases your speed.", self.description_font),
                                    "speed 2": self.wrapped_text(text_surface_base, "Increases your speed even more!", self.description_font),
                                    "speed 3": self.wrapped_text(text_surface_base, "Increases your speed to the max!!", self.description_font),
                                    "capacity 1": self.wrapped_text(text_surface_base, "Allows you to pick up +1 passenger, for a total of two.", self.description_font),
                                    "capacity 2": self.wrapped_text(text_surface_base, "Allows you to pick up +1 passenger, for a total of three.", self.description_font),
                                    "capacity 3": self.wrapped_text(text_surface_base, "Allows you to pick up +1 passenger, for the max of four.", self.description_font)
                            }  

        self.star_icon = assets.get_ui("star_icon")

    def click(self, mouse_position, stars):
        if self.purchase_button.rect.collidepoint(mouse_position):
            if self.upgrade_manager.can_purchase(self.current_upgrade, stars):
                upgrade_to_buy = self.current_upgrade
                self.update_carousel()
                return upgrade_to_buy
        if self.left_arrow.rect.collidepoint(mouse_position):
            self.current_upgrade = self.carousel[self.carousel.index(self.current_upgrade) - 1]
        if self.right_arrow.rect.collidepoint(mouse_position):
            if self.carousel.index(self.current_upgrade) == (len(self.carousel)-1):
                self.current_upgrade = self.carousel[0]
            else:
                self.current_upgrade = self.carousel[self.carousel.index(self.current_upgrade) + 1]

    def update_carousel(self):
        if "speed" in self.current_upgrade:
            if self.current_upgrade == "speed 2":
                self.carousel[self.carousel.index(self.current_upgrade)] = "speed 3"
                self.current_upgrade = "speed 3"
            if self.current_upgrade == "speed 1":
                self.carousel[self.carousel.index(self.current_upgrade)] = "speed 2"
                self.current_upgrade = "speed 2"
        elif "capacity" in self.current_upgrade:
            if self.current_upgrade == "capacity 2":
                self.carousel[self.carousel.index(self.current_upgrade)] = "capacity 3"
                self.current_upgrade = "capacity 3"
            if self.current_upgrade == "capacity 1":
                self.carousel[self.carousel.index(self.current_upgrade)] = "capacity 2"
                self.current_upgrade = "capacity 2"

    def draw(self, screen):
        self.draw_background(screen)
        screen.blit(self.upgrade_icons[self.current_upgrade], ((screen.get_width() // 2) - (self.upgrade_icons[self.current_upgrade].get_width() // 2), self.menu_height * 0.25))
        screen.blit(self.upgrade_titles[self.current_upgrade], ((screen.get_width() // 2) - (self.upgrade_titles[self.current_upgrade].get_width() // 2), self.menu_height * 0.6))
        screen.blit(self.upgrade_descriptions[self.current_upgrade], ((screen.get_width() // 2) - (self.upgrade_descriptions[self.current_upgrade].get_width() // 2), self.menu_height * 0.75))
        self.left_arrow.draw(screen)
        self.right_arrow.draw(screen)
        if self.upgrade_manager.has_upgrade(self.current_upgrade):
            self.purchase_button.draw(screen, "X", (40, 40, 40), (120, 120, 120))
        else:
            x, y = self.purchase_button.draw(screen, str(self.upgrade_manager.upgrades[self.current_upgrade]["cost"]), None, (255, 255, 255), 25).topright
            screen.blit(self.star_icon, (x+10, y-10))

    def wrapped_text(self, base, text, font):
        surface = base.copy()
        lines = []
        words = text.split(' ')
        current_line = []
        
        for word in words:
            test_line = ' '.join(current_line + [word])
            if font.size(test_line)[0] <= surface.get_width():
                current_line.append(word)
            else:
                if current_line:
                    lines.append(' '.join(current_line))
                current_line = [word]
        lines.append(' '.join(current_line))

        y = 0

        for line in lines:
            line_surface = font.render(line, True, (255, 255, 255))
            surface.blit(line_surface, line_surface.get_rect(centerx=(surface.get_width() // 2), top=y))
            y += font.get_linesize()

        return surface

    def draw_background(self, screen):
        width, height = screen.get_size()
        menu_width = int(width * 0.95)
        menu_height = int(height * 0.95)

        background = pygame.Surface((menu_width, menu_height), pygame.SRCALPHA)
        pygame.draw.rect(background, (20, 20, 20, 220), (0, 0, menu_width, menu_height), border_radius=20)
        pygame.draw.rect(background, (255, 255, 255, 255), (0, 0, menu_width, menu_height), width=5,border_radius=20)
        screen.blit(background, (width * 0.025, height * 0.025))

class Button:
    def __init__(self, rect, color, text, font):
        self.rect = rect
        self.color = color
        self.text = text
        self.font = font

    def draw(self, screen, text = None, color = None, font_color = (255, 255, 255), offset = 0):
        if text == None:
            text = self.text
        if color == None:
            color = self.color
        if self.rect.collidepoint(pygame.mouse.get_pos()): # hovered
            if color != "transparent":
                pygame.draw.rect(screen, tuple(i + j for i, j in zip(color, (40, 40, 40))), self.rect, border_radius=10)
            text_surface = self.font.render(text, True, (210, 210, 210))
        else:
            if color != "transparent":
                pygame.draw.rect(screen, color, self.rect, border_radius=10)
            text_surface = self.font.render(text, True, font_color)
        text_rect = text_surface.get_rect(center=(self.rect.centerx - offset, self.rect.centery))
        screen.blit(text_surface, text_rect)
        return text_rect
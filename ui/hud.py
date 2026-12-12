import pygame
from ui.upgrade_menu import UpgradeMenu
from ui.minimap import Minimap
from ui.star_counter import Star_Counter

class HUD:
    def __init__(self, screen, assets, upgrades, creatures):
        self.assets = assets
        self.upgrade_menu = UpgradeMenu(screen.get_size(), assets, upgrades)
        creature_map = {
                            creatures[0] : (assets.get_ui("green1_mm_grey"), assets.get_ui("green1_mm_color")),
                            creatures[1] : (assets.get_ui("green2_mm_grey"), assets.get_ui("green2_mm_color")),
                            creatures[2] : (assets.get_ui("red1_mm_grey"), assets.get_ui("red1_mm_color")),
                            creatures[3] : (assets.get_ui("red2_mm_grey"), assets.get_ui("red2_mm_color")),
                            creatures[4] : (assets.get_ui("blue1_mm_grey"), assets.get_ui("blue1_mm_color")),
                            creatures[5] : (assets.get_ui("blue2_mm_grey"), assets.get_ui("blue2_mm_color")),
                            creatures[6] : (assets.get_ui("pink1_mm_grey"), assets.get_ui("pink1_mm_color")),
                            creatures[7] : (assets.get_ui("pink2_mm_grey"), assets.get_ui("pink2_mm_color")),
                            creatures[8] : (assets.get_ui("white1_mm_grey"), assets.get_ui("white1_mm_color")),
                            creatures[9] : (assets.get_ui("white2_mm_grey"), assets.get_ui("white2_mm_color")),
                            creatures[10] : (assets.get_ui("purple1_mm_grey"), assets.get_ui("purple1_mm_color"))
                        }
        self.minimap = Minimap(assets.get_ui("minimap"), creature_map)
        self.star_counter = Star_Counter(assets.get_font("starcounter"))

    def draw(self, screen, stars, creatures, has_scanner):
        if self.minimap.active:
            self.minimap.draw(screen, creatures, has_scanner)
        if self.upgrade_menu.active:
            self.upgrade_menu.draw(screen)
        self.star_counter.draw(screen, stars, self.assets.get_ui("star_icon"))
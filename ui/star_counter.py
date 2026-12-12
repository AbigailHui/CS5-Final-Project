class Star_Counter:
    def __init__(self, font):
        self.font = font
        self.displayed_count = None
        self.text_surface = None

    def draw(self, screen, stars, star_icon):
        if stars != self.displayed_count:
            self.displayed_count = stars
            self.text_surface = self.font.render(str(stars), True, (255, 255, 255))

        screen.blit(self.text_surface, (screen.get_width() * 0.9 - self.text_surface.get_width() - star_icon.get_width(), screen.get_height() * 0.05))
        screen.blit(star_icon, (screen.get_width() * 0.9 - star_icon.get_width() + 20, screen.get_height() * 0.05 - (self.text_surface.get_height() // 2)))
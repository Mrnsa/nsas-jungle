import pygame

class Player(pygame.sprite.Sprite):
    """
    The main character that runs through the jungle.
    Controls: left/right/up/down within 5 lanes.
    """
    WIDTH = 50
    HEIGHT = 50
    COLOR = (0, 128, 255)  # Blue

    def __init__(self, screen_width, screen_height, total_lanes=5):
        super().__init__()
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.lane = total_lanes // 2  # Start in middle lane
        self.total_lanes = total_lanes

        self.image = pygame.Surface((self.WIDTH, self.HEIGHT))
        self.image.fill(self.COLOR)
        self.rect = self.image.get_rect()
        
        # Place at start of jungle
        lane_height = screen_height // total_lanes
        self.rect.x = 50  # start a bit from left edge
        self.rect.y = self.lane * lane_height + (lane_height // 2) - (self.HEIGHT // 2)

    def update(self, action=None):
        lane_height = self.screen_height // self.total_lanes
        if action == "up" and self.lane > 0:
            self.lane -= 1
        elif action == "down" and self.lane < self.total_lanes - 1:
            self.lane += 1
        # Snap player to new lane
        self.rect.y = self.lane * lane_height + (lane_height // 2) - (self.HEIGHT // 2)
        # Optionally, implement left/right movement for more depth

    def move_left(self):
        if self.rect.x > 0:
            self.rect.x -= 20

    def move_right(self):
        if self.rect.x < self.screen_width - self.WIDTH:
            self.rect.x += 20

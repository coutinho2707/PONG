import pygame
from settings import WIDTH, WHITE


class ScoreBoard:
    def __init__(self):
        self.score1 = 0
        self.score2 = 0
        self.font = pygame.font.SysFont(None, 36)

    def add_point(self, player):
        if player == 1:
            self.score1 += 1
        else:
            self.score2 += 1

    def draw(self, screen):
        text = self.font.render(f"{self.score1} - {self.score2}", True, WHITE)
        screen.blit(text, text.get_rect(center=(WIDTH // 2, 30)))

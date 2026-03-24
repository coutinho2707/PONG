import pygame
from settings import WIDTH, HEIGHT, BLACK, WHITE


class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font_title = pygame.font.SysFont(None, 50)
        self.font_blink = pygame.font.SysFont(None, 26)

    def show(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    return True

            self.screen.fill(BLACK)
            title = self.font_title.render("Pong", True, WHITE)
            self.screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 4 + 50)))

            if pygame.time.get_ticks() % 2000 < 1000:
                hint = self.font_blink.render("Pressione ESPAÇO para jogar", True, WHITE)
                self.screen.blit(hint, hint.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60)))

            pygame.display.flip()

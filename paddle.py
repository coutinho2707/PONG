import pygame
from settings import HEIGHT, PADDLE_WIDTH, PADDLE_HEIGHT, SPEED, WHITE


class Paddle:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, direction):
        self.y += direction * SPEED
        self.y = max(0, min(self.y, HEIGHT - PADDLE_HEIGHT))

    def rect(self):
        return pygame.Rect(self.x, self.y, PADDLE_WIDTH, PADDLE_HEIGHT)

    def draw(self, screen):
        pygame.draw.rect(screen, WHITE, self.rect())

    def auto_follow(self, ball):
        center = self.y + PADDLE_HEIGHT // 2
        if center < ball.y:
            self.move(1)
        elif center > ball.y:
            self.move(-1)

import pygame
from settings import WIDTH, HEIGHT, BALL_SIZE, SPEED, WHITE


class Ball:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH // 2 - BALL_SIZE // 2
        self.y = HEIGHT // 2 - BALL_SIZE // 2
        self.vel_x = SPEED
        self.vel_y = SPEED

    def move(self):
        self.x += self.vel_x
        self.y += self.vel_y
        self.hit_wall = False
        if self.y <= 0 or self.y >= HEIGHT - BALL_SIZE:
            self.vel_y = -self.vel_y
            self.hit_wall = True

    def rect(self):
        return pygame.Rect(self.x, self.y, BALL_SIZE, BALL_SIZE)

    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (self.x, self.y), BALL_SIZE)

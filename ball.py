import pygame
import random
from settings import WIDTH, HEIGHT, BALL_SIZE, SPEED, WHITE


class Ball:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = WIDTH // 2 - BALL_SIZE // 2
        self.y = HEIGHT // 2 - BALL_SIZE // 2

        # direção inicial aleatória REAL
        self.vel_x = random.uniform(-SPEED, SPEED)
        self.vel_y = random.uniform(-SPEED, SPEED)

        self._fix_min_speed()
        self.hit_wall = False

    def _fix_min_speed(self):
        # evita bola quase parada ou bugada
        if abs(self.vel_x) < SPEED * 0.6:
            self.vel_x = SPEED * 0.6 * (1 if self.vel_x >= 0 else -1)

        if abs(self.vel_y) < SPEED * 0.6:
            self.vel_y = SPEED * 0.6 * (1 if self.vel_y >= 0 else -1)

    def _randomize_angle(self):
        # mantém velocidade controlada (não explode)
        self.vel_x = random.uniform(-SPEED, SPEED)
        self.vel_y = random.uniform(-SPEED, SPEED)

        self._fix_min_speed()

    def bounce_wall(self):
        self.vel_y = -self.vel_y
        self._randomize_angle()
        self.hit_wall = True

    def bounce_paddle(self):
        self.vel_x = -self.vel_x
        self._randomize_angle()

    def move(self):
        self.x += self.vel_x
        self.y += self.vel_y

        self.hit_wall = False

        # colisão topo/baixo
        if self.y <= 0 or self.y >= HEIGHT - BALL_SIZE:
            self.bounce_wall()

        # ⚠️ proteção pra não sumir lateralmente
        if self.x < -BALL_SIZE or self.x > WIDTH + BALL_SIZE:
            self.reset()

    def rect(self):
        return pygame.Rect(self.x, self.y, BALL_SIZE, BALL_SIZE)

    def draw(self, screen):
        pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), BALL_SIZE)
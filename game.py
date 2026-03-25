import pygame
import sys
from settings import WIDTH, HEIGHT, BLACK, FPS, PADDLE_WIDTH, PADDLE_HEIGHT, BALL_SIZE, MAX_SCORE
from ball import Ball
from paddle import Paddle
from score import ScoreBoard
from menu import Menu
from sound import SoundManager


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pong")
        self.clock = pygame.time.Clock()
        self.menu = Menu(self.screen)
        self.sound = SoundManager()

    def play(self):
        player1 = Paddle(15, HEIGHT // 2 - PADDLE_HEIGHT // 2)
        player2 = Paddle(WIDTH - 15 - PADDLE_WIDTH, HEIGHT // 2 - PADDLE_HEIGHT // 2)
        ball = Ball()
        scoreboard = ScoreBoard()

        self.sound.play_music()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.sound.stop_music()
                    return False

            ball.move()

            if ball.rect().colliderect(player1.rect()) or ball.rect().colliderect(player2.rect()):
                ball.vel_x = -ball.vel_x
                self.sound.play_hit()

            if ball.x <= 0:
                scoreboard.add_point(2)
                ball.reset()
                ball.vel_x = -ball.vel_x
                if scoreboard.score2 >= MAX_SCORE:
                    self.sound.stop_music()
                    self.sound.play_opponent_win()
                    return True
                self.sound.play_opponent_score()

            if ball.x >= WIDTH - BALL_SIZE:
                scoreboard.add_point(1)
                ball.reset()
                ball.vel_x = -ball.vel_x
                if scoreboard.score1 >= MAX_SCORE:
                    self.sound.stop_music()
                    self.sound.play_player_win()
                    return True
                self.sound.play_player_score()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_UP]:
                player1.move(-1)
            if keys[pygame.K_DOWN]:
                player1.move(1)

            player2.auto_follow(ball)

            self.screen.fill(BLACK)
            player1.draw(self.screen)
            player2.draw(self.screen)
            ball.draw(self.screen)
            scoreboard.draw(self.screen)

            pygame.display.flip()
            self.clock.tick(FPS)

    def run(self):
        while True:
            if not self.menu.show():
                break
            if not self.play():
                break
        pygame.quit()
        sys.exit()

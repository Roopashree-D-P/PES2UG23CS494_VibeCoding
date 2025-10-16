import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, sounds):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.sounds = sounds

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height, sounds)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.win_score = 5
        self.game_over = False

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_over:
            return

        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            self.sounds["score"].play()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()
            self.sounds["score"].play()

        self.ai.auto_track(self.ball, self.height)

        self.check_game_over()

    def check_game_over(self):
        if self.player_score == self.win_score or self.ai_score == self.win_score:
            self.game_over = True

    def render(self, screen):
        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

        if self.game_over:
            winner = "Player Wins!" if self.player_score == self.win_score else "AI Wins!"
            text = self.font.render(winner, True, WHITE)
            screen.blit(text, (self.width//2 - text.get_width()//2, self.height//2 - 30))
            sub_text = self.font.render("Press 3, 5, or 7 for new game, or ESC to quit.", True, WHITE)
            screen.blit(sub_text, (self.width//2 - sub_text.get_width()//2, self.height//2 + 10))

    def reset_game(self, new_win_score):
        self.player_score = 0
        self.ai_score = 0
        self.win_score = new_win_score
        self.ball.reset()
        self.game_over = False

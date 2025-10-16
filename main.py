import pygame
from game.game_engine import GameEngine

pygame.init()
pygame.mixer.init()

# Load sounds
sounds = {
    "paddle": pygame.mixer.Sound("sounds/paddle_hit.wav"),
    "wall": pygame.mixer.Sound("sounds/wall_bounce.wav"),
    "score": pygame.mixer.Sound("sounds/score.wav")
}

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

clock = pygame.time.Clock()
FPS = 60

engine = GameEngine(WIDTH, HEIGHT, sounds)

def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if engine.game_over:
            if keys[pygame.K_3]:
                engine.reset_game(3)
            elif keys[pygame.K_5]:
                engine.reset_game(5)
            elif keys[pygame.K_7]:
                engine.reset_game(7)
            elif keys[pygame.K_ESCAPE]:
                running = False
        else:
            engine.handle_input()
            engine.update()

        engine.render(SCREEN)
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()

if __name__ == "__main__":
    main()

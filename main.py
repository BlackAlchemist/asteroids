import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()
    time = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    main_player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)

    #-----GAME LOOP-------------
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
        screen.fill("black")
        main_player.draw(screen)

        pygame.display.flip()
        dt = (time.tick(60) / 1000)
        #print(f"Delta Time: {dt}")

if __name__ == "__main__":
    main()

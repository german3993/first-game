from constants import *
from circleshape import *
from player import *
from asteroidfield import *
from shot import *
import pygame
import sys

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    #Groups:
    updatables_group = pygame.sprite.Group()
    drawables_group = pygame.sprite.Group()
    asteroids_group = pygame.sprite.Group()
    shots_group = pygame.sprite.Group()
    #Containers:
    AsteroidField.containers = (updatables_group)
    Asteroid.containers = (updatables_group, drawables_group, asteroids_group)
    Player.containers = (updatables_group, drawables_group)
    Shot.containers = (updatables_group, drawables_group, shots_group)
    #Objects:
    player_one = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatables_group.update(dt)
        for asteroid in asteroids_group:
            if asteroid.collision(player_one) == True:
                sys.exit("Game Over!")
            for bullet in shots_group:
                if bullet.collision(asteroid) == True:
                    bullet.kill()
                    asteroid.split()
        for object in drawables_group:
            object.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000       
    
if __name__ == "__main__":
    main()

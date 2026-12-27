import pygame, sys, random
from pygame.locals import *

pygame.init()
screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Дождь и зонтик")
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
clock = pygame.time.Clock()
umbrella_image = pygame.image.load("../#01/umbrella.png")


class Raindrop:
    def __init__(self):
        self.x = random.randint(0, 1000)
        self.y = -5

    def move(self):
        self.y += 7

    def draw(self):
        pygame.draw.line(screen, BLACK, (self.x, self.y), (self.x, self.y + 5), 2)

    def off_screen(self):
        return self.y > 600


class Mike:
    def __init__(self):
        self.x = 300
        self.y = 400

    def draw(self):
        screen.blit(umbrella_image, (self.x, self.y))

    def hit_by(self, raindrop):
        return pygame.Rect(self.x, self.y, 179, 200).collidepoint(raindrop.x, raindrop.y)


raindrops = []
mike = Mike()



while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    raindrops.append(Raindrop())
    screen.fill(WHITE)
    mike.draw()

    i = 0
    while i < len(raindrops):
        raindrops[i].move()
        raindrops[i].draw()
        if raindrops[i].off_screen() or mike.hit_by(raindrops[i]):
            del raindrops[i]
        i += 1

    print(len(raindrops))
    pygame.display.update()
    clock.tick(50)

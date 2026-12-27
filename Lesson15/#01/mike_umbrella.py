import pygame, sys
from pygame.locals import*
pygame.init()
screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("Майк с зонтиком")
WHITE =(255, 255, 255)
BLACK = (0, 0, 0)
clock = pygame.time.Clock()
umbrella_image = pygame.image.load("../#02/umbrella.png")

class Mike():
    def __init__(self):
        self.x = 300
        self.y = 400

    def draw(self):
        screen.blit(umbrella_image, (self.x, self.y))

mike = Mike()
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(WHITE)
    mike.draw()
    pygame.display.update()
    clock.tick(50)
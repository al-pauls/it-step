import pygame, sys, random
from pygame.locals import *
from common import color
from common import pg

BLACK = color.BLACK
screen = pg.init_screen((500, 500), "Диско", color.BLACK)
timer = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    COLOR = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
    pygame.draw.circle(screen, COLOR, (300, 200), 100)
    pygame.display.update()
    timer.tick(1)
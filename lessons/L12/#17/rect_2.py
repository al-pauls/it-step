import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((640, 480), "Контур прямоугольника", color.GREEN)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.rect(screen, color.BLUE, (300, 250,40,80), 4)
    pygame.display.update()
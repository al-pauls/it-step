import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((640, 480), "Контур элипса", color.GREEN)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.ellipse(screen, color.RED, (300, 250,40,80), 2)
    pygame.display.update()
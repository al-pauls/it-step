import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((640, 480), "многоугольник", color.GREEN)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.polygon(screen, color.RED, ((146,0),( 291,106),(236,277),(56,277),(0,106)))
    pygame.display.update()
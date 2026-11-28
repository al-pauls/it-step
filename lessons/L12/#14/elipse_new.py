import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((640, 480), "Контур элипса", color.RED)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.ellipse(screen, color.YELLOW, (100, 150,80,150), 12)
    pygame.draw.ellipse(screen, color.BLUE, (300, 200,150,80), 15)
    pygame.display.update()
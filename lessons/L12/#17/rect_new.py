import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((750, 750), "Четыре прямоугольника", color.BLACK)
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.rect(screen, color.BLUE, (100, 100,500,500), 5)
    pygame.draw.rect(screen, color.RED, (150, 150,400,400), 10)
    pygame.draw.rect(screen, color.GREEN, (250, 300,200,50))
    pygame.draw.rect(screen, color.YELLOW, (200, 400,300,30))
    pygame.display.update()
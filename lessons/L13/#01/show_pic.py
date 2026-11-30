import pygame, sys
from pygame.locals import *
from common import color,pg

s = pg.init_screen((600,600), "Смайлик", color.BLACK)
pic = pygame.image.load("sm.png")

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    s.blit(pic, (100,100))
    pygame.display.update()
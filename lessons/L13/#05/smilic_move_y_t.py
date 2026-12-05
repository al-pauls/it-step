import pygame, sys
from pygame.locals import *
from common import color,pg

s = pg.init_screen((600,600), "Смайлик движется", color.BLACK)
pic = pygame.image.load("sm.png")
picy = 0
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    picy += 1
    s.blit(pic, (100,picy))
    pygame.display.update()
    clock.tick(50)
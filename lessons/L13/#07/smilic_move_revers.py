import pygame, sys
from pygame.locals import *
from common import color,pg

s = pg.init_screen((600,600), " движение по горизонтали", color.BLACK)
pic = pygame.image.load("sm.png")
picx = 600
picy = 600
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    picx -= 1
    picy -= 1
    s.blit(pic, (picx,picy))
    pygame.display.update()
    clock.tick(50)
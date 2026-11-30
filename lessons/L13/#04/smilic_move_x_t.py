import pygame, sys
from pygame.locals import *
from common import color,pg

s = pg.init_screen((600,600), "Смайлик движется", color.BLACK)
pic = pygame.image.load("sm.png")
picx = 0
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    picx += 1
    s.blit(pic, (picx,100))
    pygame.display.update()
    clock.tick(50)
import pygame, sys, random
from pygame.locals import *
from common import color, pg

screen = pg.init_screen((800, 800), "сто случайных точек", color.BLACK)
colors = [0] * 100
locations = [0] * 100
sizes = [0] * 100
timer = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    for n in range(100):
       colors[n] = (random.randint(0,255),random.randint(0,255),random.randint(0,255))
       locations[n] = (random.randint(0,800),random.randint(0,800))
       sizes[n] = (random.randint(10,100))
       pygame.draw.circle(screen, colors[n], locations[n], sizes[n])
    pygame.display.update()

    timer.tick(1)


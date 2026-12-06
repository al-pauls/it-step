import pygame, sys
from pygame.locals import *
from common import color
from common import pg


screen = pg.init_screen((640, 480), "многоугольник", color.GREEN)

# шестиугольник состоит из равностороних триугольников
# высота триугольника равна а * корень из 3 / 2


x = 180
h = x * 1.73 / 2

p1 = (x / 2, 0)
p2 = (x/2 + x, 0)
p3 = (x*2, h)
p4 = (x + x / 2, h * 2)
p5 = (x / 2, h * 2)
p6 = (0, h)


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.draw.polygon(screen, color.RED, (p1, p2, p3, p4, p5, p6))
    pygame.display.update()
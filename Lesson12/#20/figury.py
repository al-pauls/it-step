import pygame, sys
from pygame.locals import *
from common import color
from common import pg

# шестиугольник состоит из равностороних триугольников
# высота триугольника равна а * корень из 3 / 2
def s(a, d, x, y):
    h = a * 1.73 / 2

    p1 = (a / 2 + x, 0 + y)
    p2 = (a / 2 + a + x, 0 + y)
    p3 = (a * 2 +x, h +y)
    p4 = (a + a / 2 + x, h * 2 +y)
    p5 = (a / 2 + x, h * 2 + y)
    p6 = (0 + x, h +y)
    pygame.draw.polygon(screen, color.GREEN, (p1, p2, p3, p4, p5, p6), d)

screen = pg.init_screen((640, 480), "фигуры", color.GRAY)

s(80, 5, 150, 150)
s(50, 0, 180, 175)
pygame.draw.circle(screen, color.RED, (90, 90), 80,5)
pygame.draw.circle(screen, color.RED, (90, 90), 60)
x1 = 300
y1 = 300
w1 = 300
h1 = 120
pygame.draw.rect(screen, color.BLUE, (x1, y1, w1, h1),5)
w2 = 200
h2 = 60
x2 = x1 + (w1 - w2) / 2
y2 = y1 + (h1 - h2) / 2
pygame.draw.rect(screen, color.BLUE, (x2, y2, w2, h2))
pygame.display.update()

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()


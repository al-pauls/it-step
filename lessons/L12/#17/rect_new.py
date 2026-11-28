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

    x1 = 100
    y1 = 100
    w1 = 500
    h1 = 500
    pygame.draw.rect(screen, color.BLUE, (x1, y1, w1, h1), 5)

    x2 = x1 + 50
    y2 = y1 + 50
    w2 = w1 - 100
    h2 = h1 - 100
    pygame.draw.rect(screen, color.RED, (x2, y2, w2, h2), 10)

    w3 = 150
    h3 = 50
    x3 = x2 + (w2 - w3) / 2
    y3 = 300
    pygame.draw.rect(screen, color.GREEN, (x3, y3, w3, h3))

    w4 = 300
    h4 = 30
    x4 = x2 + (w2-w4) / 2
    y4 = 400

    pygame.draw.rect(screen, color.YELLOW, (x4, y4, w4,h4))
    pygame.display.update()
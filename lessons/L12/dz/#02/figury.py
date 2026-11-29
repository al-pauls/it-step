import pygame, sys
from pygame.locals import *
from common import color
from common import pg

w = 500
h = 500

screen = pg.init_screen((w, h), "фигуры", color.GREEN)
pygame.draw.line(screen, color.GRAY, (0,0) ,(w,h),5)
pygame.draw.line(screen, color.GRAY, (0,h) ,(w,0),5)

# Эллипс слева
w1 = 60
h1 = 200
x1 = 40
y1 = (h - h1) / 2
pygame.draw.ellipse(screen, color.BLUE, (x1,y1,w1,h1))

# Желтая порлоса
w2 = w
h2 = 20
x2 = 0
y2 = (h - h2) / 2
pygame.draw.rect(screen, color.YELLOW, (x2,y2,w2,h2))

# Эллипс справа
w3 = w1
h3 = h1
x3 = w - x1 - w3
y3 = y1
pygame.draw.ellipse(screen, color.BLUE, (x3,y3,w3,h3))

# Круги
x4 = w / 2
y4 = h / 2
pygame.draw.circle(screen, color.BLACK, (x4,y4),30)
x5 = x4
y5 = y4
pygame.draw.circle(screen, color.YELLOW, (x5,y5),40,5)
x6 = x4
y6 = y4
pygame.draw.circle(screen, color.WHITE, (x6,y6),50,5)
x7 = x4
y7 = y4
pygame.draw.circle(screen, color.BLUE, (x7,y7),60,5)
x8 = x4
y8 = y4
pygame.draw.circle(screen, color.RED, (x8,y8),70,5)

pygame.draw.circle(screen, color.GRAY, (x8,y8),80,5)
w9 = 250
h9 = 50
x9 = (w - w9) / 2
y9 = 40
pygame.draw.rect(screen, color.RED, (x9,y9,w9,h9))
w10 = 250
h10 = 50
x10 = (w - w9) / 2
y10 = h - y9 - h10
pygame.draw.rect(screen, color.RED, (x10,y10,w10,h10))
pygame.display.update()


while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()


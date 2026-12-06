import pygame, sys
from pygame.locals import*
pygame.init()
screen = pygame.display.set_mode((600, 600))

pygame.display.set_caption("Смайлик")
pic = pygame.image.load("CrazySmile.bmp")

while True:
    for event in pygame.event. get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    screen.blit(pic, (100,100))
    pygame.display. update()

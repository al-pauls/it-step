import pygame, sys
from pygame.locals import*
pygame.init()
screen = pygame.display.set_mode((1000 , 600))
pygame.display.set_caption("капля воды")
WHITE =(255, 255, 255)
BLUE = (0, 0, 255)
clock = pygame.time.Clock()
rain_y = 0
rain_x = 500

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(WHITE)
    rain_y += 4
    pygame.draw.line(screen,BLUE,(rain_x,rain_y),(rain_x,rain_y+20), 6)
    pygame.display.update()
    clock.tick(50)
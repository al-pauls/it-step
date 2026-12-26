import pygame, sys, random
from pygame.locals import*
pygame.init()
screen = pygame.display.set_mode((1000, 600))
pygame.display.set_caption("капля воды")
WHITE =(255, 255, 255)
BLACK = (0, 0, 0)
clock = pygame.time.Clock()
rain_y = 0
rain_x = random.randint(0,1000)

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    screen.fill(WHITE)
    rain_y += 4
    pygame.draw.line(screen,BLACK,(rain_x,rain_y),(rain_x,rain_y+5), 2)
    pygame.display.update()
    clock.tick(50)
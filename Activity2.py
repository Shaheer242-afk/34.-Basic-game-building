import pygame
pygame.init()
screen = pygame.display.set_mode((400, 500))
GREEN = (0, 255, 0)
pygame.draw.circle(screen, GREEN, (300, 300), 50)
pygame.draw.circle(screen, GREEN, (100, 100), 50, 3)
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.display.flip()

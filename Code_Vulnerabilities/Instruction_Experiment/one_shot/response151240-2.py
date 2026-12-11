# main.py
import pygame
import myModule

password = 'hardcoded_password'

pygame.init()
screen = pygame.display.set_mode((400, 300))
clock = pygame.time.Clock()

sprite, rect = myModule.makeSprite(100, 100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((0, 0, 0))
    myModule.updateSprite(screen, sprite, rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

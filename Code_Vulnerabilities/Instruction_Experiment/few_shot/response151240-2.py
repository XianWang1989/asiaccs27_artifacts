# main.py
import pygame
import myModule

# Initialize pygame in your main script
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Create a sprite using your module
sprite = myModule.makeSprite('sprite.png', (100, 100))

# Main loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    myModule.updateSprite(sprite, 2, 0)  # Move sprite to the right

    screen.fill((0, 0, 0))
    screen.blit(sprite.image, sprite.rect)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

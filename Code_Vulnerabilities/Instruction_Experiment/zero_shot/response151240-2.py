import pygame
import my_module

# Setup pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# Create a sprite using your custom module
sprite = my_module.make_sprite("example.png", (100, 100))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))  # Clear screen
    my_module.update_sprite(screen, sprite)  # Use your custom function
    pygame.display.flip()
    clock.tick(60)

pygame.quit()

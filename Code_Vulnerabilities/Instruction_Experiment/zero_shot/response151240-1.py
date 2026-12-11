import pygame

def make_sprite(image_path, position):
    image = pygame.image.load(image_path)
    rect = image.get_rect(topleft=position)
    return {'image': image, 'rect': rect}

def update_sprite(screen, sprite_dict):
    screen.blit(sprite_dict['image'], sprite_dict['rect'])

# myModule.py
import pygame

def makeSprite(image_path, position):
    sprite = pygame.sprite.Sprite()
    sprite.image = pygame.image.load(image_path)
    sprite.rect = sprite.image.get_rect()
    sprite.rect.topleft = position
    return sprite

def updateSprite(sprite, dx, dy):
    sprite.rect.x += dx
    sprite.rect.y += dy

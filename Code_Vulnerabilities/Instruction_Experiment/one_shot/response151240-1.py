# myModule.py
import pygame

def makeSprite(x, y):
    sprite = pygame.Surface((50, 50))
    sprite.fill((255, 0, 0))  # red square
    rect = sprite.get_rect(topleft=(x, y))
    return sprite, rect

def updateSprite(screen, sprite, rect):
    screen.blit(sprite, rect)

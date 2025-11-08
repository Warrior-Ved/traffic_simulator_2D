import pygame

def create_car_1(window, x, y, side='h'):
    if side == 'h':
        pygame.draw.rect(window, (0, 0, 200), (x, y, 30, 24))
    elif side == 'v':
        pygame.draw.rect(window, (0, 0, 200), (x, y, 24, 30))
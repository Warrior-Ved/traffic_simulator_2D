import pygame
from . import traffic_signal

def update_main_window(window, traffic_signal_dict):
    window.fill((255, 255, 255))
    # Main Roads #
    pygame.draw.rect(window, (80, 80, 80), (0, 275, 800, 250))
    pygame.draw.rect(window, (80, 80, 80), (315, 0, 170, 800))
    # Median/Lane Markings (white) #
    pygame.draw.rect(window, (255, 255, 255), (0, 390, 315, 20))
    pygame.draw.rect(window, (255, 255, 255), (485, 390, 315, 20))
    pygame.draw.rect(window, (255, 255, 255), (390, 0, 20, 275))
    pygame.draw.rect(window, (255, 255, 255), (390, 525, 20, 275))
    # Dashed Lane Markers #
    pygame.draw.rect(window, (255, 255, 255), (0, 350, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (485, 350, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (350, 0, 5, 275))
    pygame.draw.rect(window, (255, 255, 255), (350, 525, 5, 315))
    pygame.draw.rect(window, (255, 255, 255), (0, 310, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (485, 310, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (0, 445, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (485, 445, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (445, 0, 5, 275))
    pygame.draw.rect(window, (255, 255, 255), (445, 525, 5, 275))
    pygame.draw.rect(window, (255, 255, 255), (0, 485, 315, 5))
    pygame.draw.rect(window, (255, 255, 255), (485, 485, 315, 5))
    # stop lines (light gray) for visualization at each approach #
    pygame.draw.rect(window, (200, 200, 200), (310, 275, 5, 250))  # from left
    pygame.draw.rect(window, (200, 200, 200), (485, 275, 5, 250))  # from right
    pygame.draw.rect(window, (200, 200, 200), (315, 270, 170, 5))  # from top
    pygame.draw.rect(window, (200, 200, 200), (315, 525, 170, 5))  # from bottom
    # Traffic Signals #
    traffic_signal.draw_traffic_signal(window, (240, 530), traffic_signal_dict["left"][0], "h") # Left
    traffic_signal.draw_traffic_signal(window, (280, 200), traffic_signal_dict["top"][0], "v") # Top
    traffic_signal.draw_traffic_signal(window, (490, 240), traffic_signal_dict["right"][0], "h") # Right
    traffic_signal.draw_traffic_signal(window, (490, 530), traffic_signal_dict["bottom"][0], "v") # Bottom



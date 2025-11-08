import pygame

# Colors
GREEN = (0, 200, 0)
YELLOW = (240, 200, 0)
RED = (220, 0, 0)
BLACK = (0, 0, 0)
DARK = (40, 40, 40)

def draw_traffic_signal(window: pygame.Surface, pos: tuple, signal: str, orientation="v"):
    x, y = pos
    box = pygame.Rect(x, y, 30, 70) if orientation == "v" else pygame.Rect(x, y, 70, 30)
    pygame.draw.rect(window, DARK, box, border_radius=6)
    # three bulbs: Red, Yellow, Green
    if orientation == "v":
        bulbs = [
            pygame.Rect(x+5, y+5, 20, 18),
            pygame.Rect(x+5, y+26, 20, 18),
            pygame.Rect(x+5, y+47, 20, 18)
        ]
    else:
        bulbs = [
            pygame.Rect(x+5, y+5, 18, 20),
            pygame.Rect(x+26, y+5, 18, 20),
            pygame.Rect(x+47, y+5, 18, 20)
        ]

    colors = [RED, YELLOW, (30,30,30)]
    if signal == "G":
        colors = [(30,30,30), (30,30,30), GREEN]
    elif signal == "Y":
        colors = [(30,30,30), YELLOW, (30,30,30)]
    elif signal == "R":
        colors = [RED, (30,30,30), (30,30,30)]

    for bulb, col in zip(bulbs, colors):
        pygame.draw.rect(window, col, bulb, border_radius=4)

def traffic_light_controller(traffic_signal_dict: dict, frame_pause_dict: dict = None):
    if frame_pause_dict is None:
        frame_pause_dict = {"left": [150, 30], "right": [150, 30],
                            "top": [90, 30], "bottom": [90, 30]}
    for side,signal in traffic_signal_dict.items():
        if side == "left":
            s = all([traffic_signal_dict["bottom"][0] == "R", traffic_signal_dict["right"][0] == "R",
                     traffic_signal_dict["top"][0] == "R"])
            if s and signal[0] == "R":
                traffic_signal_dict[side][0] = "G"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["left"][0] and signal[0] == "G":
                traffic_signal_dict[side][0] = "Y"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["left"][1] and signal[0] == "Y":
                traffic_signal_dict[side][0] = "R"
                traffic_signal_dict[side][1] = 0
        elif side == "top":
            s = all([traffic_signal_dict["bottom"][0] == "R", traffic_signal_dict["right"][0] == "R",
                     traffic_signal_dict["left"][0] == "R"])
            if s and signal[0] == "R":
                traffic_signal_dict[side][0] = "G"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["top"][0] and signal[0] == "G":
                traffic_signal_dict[side][0] = "Y"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["top"][1] and signal[0] == "Y":
                traffic_signal_dict[side][0] = "R"
                traffic_signal_dict[side][1] = 0
        elif side == "right":
            s = all([traffic_signal_dict["bottom"][0] == "R", traffic_signal_dict["left"][0] == "R",
                     traffic_signal_dict["top"][0] == "R"])
            if s and signal[0] == "R":
                traffic_signal_dict[side][0] = "G"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["right"][0] and signal[0] == "G":
                traffic_signal_dict[side][0] = "Y"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["right"][1] and signal[0] == "Y":
                traffic_signal_dict[side][0] = "R"
                traffic_signal_dict[side][1] = 0
        elif side == "bottom":
            s = all([traffic_signal_dict["left"][0] == "R", traffic_signal_dict["right"][0] == "R",
                     traffic_signal_dict["top"][0] == "R"])
            if s and signal[0] == "R":
                traffic_signal_dict[side][0] = "G"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["bottom"][0] and signal[0] == "G":
                traffic_signal_dict[side][0] = "Y"
                traffic_signal_dict[side][1] = 0
            elif signal[1] == frame_pause_dict["bottom"][1] and signal[0] == "Y":
                traffic_signal_dict[side][0] = "R"
                traffic_signal_dict[side][1] = 0
        traffic_signal_dict[side][1] += 1
    return traffic_signal_dict
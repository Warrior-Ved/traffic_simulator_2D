import pygame
from objects import main_window_fills, vehicles, movement, utils, traffic_signal
from random import choice

pygame.init()

screen = pygame.display.set_mode((800, 800))
clock = pygame.time.Clock()
pygame.display.set_caption("Traffic Simulator")
spawn_points = {"left": {"lane_1": (5, 415), "lane_2": (5, 455), "lane_3": (5, 495)},
                    "right": {"lane_1": (745, 360), "lane_2": (745, 320), "lane_3": (745, 280)},
                "top": {"lane_1": (360, 5), "lane_2": (320, 5)},
                "bottom": {"lane_1": (415, 745), "lane_2": (455, 745)}}
spawned_object_side, spawned_object_lane = None, None
spawned_object_dict = {}
traffic_signal_dict = {"left": ["G",0], "right": ["R", 0], "top": ["R", 0], "bottom": ["R", 0]}
object_id = 0
counter = 0
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    traffic_signal_dict = traffic_signal.traffic_light_controller(traffic_signal_dict=traffic_signal_dict)
    main_window_fills.update_main_window(screen, traffic_signal_dict)
    if spawned_object_dict is not None:
        spawned_object_dict = utils.remove_object(spawned_object_dict)
        spawned_object_dict = movement.move_vehicles(screen, spawned_object_dict, 2)
        spawned_object_dict = movement.toggle_move_stop(traffic_signal_dict, spawned_object_dict)
        spawned_object_dict = movement.turn_vehicle(spawned_object_dict)
        for object_id, object_data in spawned_object_dict.items():
            if object_data[1] in ["left", "right"]:
                vehicles.create_car_1(screen, object_data[0][0], object_data[0][1], 'h')
            else:
                vehicles.create_car_1(screen, object_data[0][0], object_data[0][1], 'v')
    if counter % 30 == 0:
        object_id = object_id + 1
        side = choice(list(spawn_points.keys()))
        if spawned_object_side == side:
            lane = list(spawn_points[side].keys())
            lane.remove(spawned_object_lane)
        else:
            lane = list(spawn_points[side].keys())
        spawned_object_side = side
        spawned_object_lane = choice(lane)
        spawned_object_point = spawn_points[side][spawned_object_lane]
        if spawned_object_side in ["left", "right"]:
            vehicles.create_car_1(screen, spawned_object_point[0], spawned_object_point[1], side='h')
            object_centre = [spawned_object_point[0] + 15, spawned_object_point[1] + 12]
        else:
            vehicles.create_car_1(screen, spawned_object_point[0], spawned_object_point[1], side='v')
            object_centre = [spawned_object_point[0] + 12, spawned_object_point[1] + 15]
        info_list = [spawned_object_point, side, spawned_object_lane, "move", object_centre]
        info_list = utils.get_path_choice(info_list)
        spawned_object_dict[object_id] = info_list
    print(spawned_object_dict)
    print(counter)
    pygame.display.update()
    counter += 1
    clock.tick(45)
pygame.quit()

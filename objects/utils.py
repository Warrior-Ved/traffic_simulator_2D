from random import choice

def remove_object(object_dict: dict):
    for object_id, object_data in object_dict.copy().items():
        if 0 > object_data[0][0] or object_data[0][0] > 800 or 0 > object_data[0][1] or object_data[0][1] > 800:
            object_dict.pop(object_id)
    return object_dict

def check_closest_point_in_front(initial_point: list, direction_to_check: str, object_dict: dict):
    # If Direction is left then check from initial_point[0] to +x direction #
    # If Direction is right then check from initial_point[0] to -x direction #
    # If Direction is top then check from initial_point[1] to +y direction #
    # If Direction is bottom then check from initial_point[1] to -y direction #
    vehicle_id_points = [[key, value[-1]] for key, value in object_dict.items()]
    min_distance, closest_vehicle = float('inf'), None
    if direction_to_check == "left":
        for vehicle in vehicle_id_points:
            if vehicle[1][0] >= initial_point[0] and abs(vehicle[1][1] - initial_point[1]) < 16:
                if vehicle[1][0] - initial_point[0] < min_distance:
                    min_distance = vehicle[1][0] - initial_point[0]
                    closest_vehicle = vehicle
        # print(min_distance, closest_vehicle)
        return min_distance, closest_vehicle
    elif direction_to_check == "right":
        for vehicle in vehicle_id_points:
            if vehicle[1][0] <= initial_point[0] and abs(vehicle[1][1] - initial_point[1]) < 16:
                if initial_point[0] - vehicle[1][0] < min_distance:
                    min_distance = initial_point[0] - vehicle[1][0]
                    closest_vehicle = vehicle
        # print(min_distance, closest_vehicle)
        return min_distance, closest_vehicle
    elif direction_to_check == "top":
        for vehicle in vehicle_id_points:
            if vehicle[1][1] >= initial_point[1] and abs(vehicle[1][0] - initial_point[0]) < 16:
                if vehicle[1][1] - initial_point[1] < min_distance:
                    min_distance = vehicle[1][1] - initial_point[1]
                    closest_vehicle = vehicle
        # print(min_distance, closest_vehicle)
        return min_distance, closest_vehicle
    elif direction_to_check == "bottom":
        for vehicle in vehicle_id_points:
            if vehicle[1][1] <= initial_point[1] and abs(vehicle[1][0] - initial_point[0]) < 16:
                if initial_point[1] - vehicle[1][1] < min_distance:
                    min_distance = initial_point[1] - vehicle[1][1]
                    closest_vehicle = vehicle
        # print(min_distance, closest_vehicle)
        return min_distance, closest_vehicle

def get_route_path_3_lanes(lane_info: str):
    route_choice = None
    if lane_info == "lane_3":
        route_choice = choice(["straight", "turn_right"])
    elif lane_info == "lane_2":
        route_choice = "straight"
    elif lane_info == "lane_1":
        route_choice = choice(["straight", "turn_left"])
    return route_choice

def get_route_path_2_lanes(lane_info: str):
    route_choice = None
    if lane_info == "lane_2":
        route_choice = choice(["straight", "turn_right"])
    elif lane_info == "lane_1":
        route_choice = choice(["straight", "turn_left"])
    return route_choice

def get_path_choice(info_list: list):
    """[spawned_object_point, side, spawned_object_lane, "move", object_centre]"""
    route_choice = None
    if info_list[1] in ["left", "right"]:
        route_choice = get_route_path_3_lanes(info_list[2])
    elif info_list[1] in ["top", "bottom"]:
        route_choice = get_route_path_2_lanes(info_list[2])
    info_list.insert(-1, route_choice)
    return info_list
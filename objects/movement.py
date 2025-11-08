from . import utils
from . import vehicles

def move_vehicles(window, object_dict, speed):
    for object_id, object_data in object_dict.items():
        m_x, m_y = object_data[0][0], object_data[0][1]
        if object_data[3] == "move":
            if object_data[1] == "left":
                m_x, m_y = object_data[0][0] + speed, object_data[0][1]
                vehicles.create_car_1(window, m_x, m_y, 'h')
            elif object_data[1] == "right":
                m_x, m_y = object_data[0][0] - speed, object_data[0][1]
                vehicles.create_car_1(window, m_x, m_y, 'h')
            elif object_data[1] == "top":
                m_x, m_y = object_data[0][0], object_data[0][1] + speed
                vehicles.create_car_1(window, m_x, m_y, 'v')
            elif object_data[1] == "bottom":
                m_x, m_y = object_data[0][0], object_data[0][1] - speed
                vehicles.create_car_1(window, m_x, m_y, 'v')
            object_dict[object_id][0] = [m_x, m_y]
            object_dict[object_id][-1] = [m_x + 15, m_y + 12] if object_data[2] in ["left", "right"] else [m_x + 12,
                                                                                                          m_y + 15]
        else:
            continue
    return object_dict

def toggle_move_stop(traffic_signal_dict, object_dict):
    for object_id, object_data in object_dict.items():
        od = object_dict.copy()
        del od[object_id]
        min_dist, closest_vehicle = utils.check_closest_point_in_front(object_data[-1], object_data[1], od)
        if min_dist < 38:
            object_dict[object_id][3] = "stop"
        elif traffic_signal_dict[object_data[1]][0] == "R":
            if object_data[1] == "left" and -20 < object_data[-1][0] - 310 < 0:
                object_dict[object_id][3] = "stop"
                print("traffic signal is red")
            elif object_data[1] == "right" and 0 < object_data[-1][0] - 490 < 20:
                object_dict[object_id][3] = "stop"
                print("traffic signal is red")
            elif object_data[1] == "top" and -20 < object_data[-1][1] - 270 < 0:
                object_dict[object_id][3] = "stop"
                print("traffic signal is red")
            elif object_data[1] == "bottom" and 0 < object_data[-1][1] - 530 < 20:
                object_dict[object_id][3] = "stop"
                print("traffic signal is red")
        elif traffic_signal_dict[object_data[1]][0] in ["Y", "G"]:
            object_dict[object_id][3] = "move"
        else:
            object_dict[object_id][3] = "move"
    return object_dict

def turn_vehicle(object_dict: dict):
    for object_id, object_data in object_dict.items():
        if object_data[-2] == "turn_right":
            if object_data[1] == "left" and 4 > object_data[0][0] - 335 >= 1:
                object_data[1], object_data[2], object_data[-2] = "top", "lane_2", "straight"
            elif object_data[1] == "right" and -4 < object_data[-1][0] - 470 <= -1:
                object_data[1], object_data[2], object_data[-2] = "bottom", "lane_2", "straight"
            elif object_data[1] == "top" and 4 > object_data[-1][1] - 295 >= 1:
                object_data[1], object_data[2], object_data[-2] = "right", "lane_3", "straight"
            elif object_data[1] == "bottom" and -4 < object_data[-1][1] - 510 <= -1:
                object_data[1], object_data[2], object_data[-2] = "left", "lane_3", "straight"
        elif object_data[-2] == "turn_left":
            if object_data[1] == "left" and 4 > object_data[0][0] - 430 >= 1:
                object_data[1], object_data[2], object_data[-2] = "bottom", "lane_1", "straight"
            elif object_data[1] == "right" and -4 < object_data[-1][0] - 375 <= -1:
                object_data[1], object_data[2], object_data[-2] = "top", "lane_1", "straight"
            elif object_data[1] == "top" and 4 > object_data[-1][1] - 430 >= 1:
                object_data[1], object_data[2], object_data[-2] = "left", "lane_1", "straight"
            elif object_data[1] == "bottom" and -4 < object_data[-1][1] - 375 <= -1:
                object_data[1], object_data[2], object_data[-2] = "right", "lane_1", "straight"
        object_dict[object_id] = object_data
    return object_dict
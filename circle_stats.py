from matplotlib.colors import rgb2hex
import math


def radius_sum(r1, r2):
    suma_ = r1 + r2
    return suma_

def euclid_distance(x1, y1, x2, y2):

    distance = math.sqrt((x2-x1)**2 + (y2 - y1)**2)
    return distance


def has_intersection(circle_1, circle_2):
    x1, y1, r1 = circle_1['x'], circle_1['y'], circle_1['r']
    x2, y2, r2 = circle_2['x'], circle_2['y'], circle_2['r']
    d = euclid_distance(circle_1['x'], circle_1['y'], circle_2['x'], circle_2['y'])
    r_sum = radius_sum(circle_1['r'], circle_2['r'])
    r_diff = abs(circle_1['r'] - circle_2['r'])
    if d > r_sum:
        return {"is_intersection": False, "intersections_count": 0}
    elif d == r_sum:
        return {"is_intersection": True, "intersections_count": 1}
    elif d < r_diff:
        return {"is_intersection": False, "intersections_count": 0}
    else:
        return {"is_intersection": True, "intersections_count": 2}

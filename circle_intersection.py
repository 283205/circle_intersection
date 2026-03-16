from circle_stats import has_intersection
from circles_intersection_draw import draw_data
circle_1 = {"x": 4, "y": 4, "r": 5}
circle_2 = {"x": -5, "y": 2, "r": 5}
result = has_intersection(circle_1, circle_2)
if result["is_intersection"]:
    print(f"Kružnice se protínají. Počet průsečíků: {result['intersections_count']}")
else:
    print("Kružnice se neprotínají.")
draw_data(circle_1, circle_2)

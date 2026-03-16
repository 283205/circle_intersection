import matplotlib.pyplot as plt
def draw_data(circle_1, circle_2):
    fig, ax = plt.subplots()  # připravení okna pro vykreslení


    c1 = plt.Circle((circle_1["x"], circle_1["y"]), circle_1["r"], fill=False, color="blue", label="Kružnice 1")
    c2 = plt.Circle((circle_2["x"], circle_2["y"]), circle_2["r"], fill=False, color="red", label="Kružnice 2")
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    ax.add_patch(c1)
    ax.add_patch(c2)

    ax.set_aspect("equal")
    plt.show()
if __name__ == "__main__":
    circle_1 = {"x": 0, "y": 0, "r": 5}
    circle_2 = {"x": 6, "y": 0, "r": 5}
    draw_data(circle_1, circle_2)
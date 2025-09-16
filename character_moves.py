from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print("Moving top")
    for x in range(780, 20, -5):
        draw_boy(x, 550)
    pass


def move_right():
    print("Moving right")
    for y in range(35, 550, 5):
        draw_boy(780, y)
    pass


def move_bottom():
    print("Moving bottom")
    for x in range(20, 780, 5):
        draw_boy(x, 35)
    pass


def move_left():
    print("Moving left")
    for y in range(550, 35, -5):
        draw_boy(20, y)
    pass


def move_rectangle():
    print("move rectangle")
    move_bottom()
    move_right()
    move_top()
    move_left()
    pass


def move_circle():
    print("move circle")
    r = 200
    for deg in range(0, 360):
        x = 400 + (r * math.cos(math.radians(deg)))
        y = 300 - (r * math.sin(math.radians(deg)))
        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


def draw_triangle_left():
    y = 70
    for x in range(20, 400, 5):
        y +=5
        draw_boy(x, y)
    pass


def draw_triangle_right():
    y = 450
    for x in range(400, 780, 5):
        y -= 5
        draw_boy(x, y)
    pass


def draw_triangle_bottom():
    for x in range(780, 20, -5):
        draw_boy(x, 70)
    pass


def move_triangle():
    print("move triangle")
    draw_triangle_left()
    draw_triangle_right()
    draw_triangle_bottom()
    pass


while True:
    # move_circle()
    move_rectangle()
    # move_triangle()
    break
    pass


close_canvas()

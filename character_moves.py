from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    for x in range(780, 20, -5):
        draw_boy(x, 550)


def move_right():
    for y in range(35, 550, 5):
        draw_boy(780, y)


def move_bottom():
    for x in range(20, 780, 5):
        draw_boy(x, 35)


def move_left():
    for y in range(550, 35, -5):
        draw_boy(20, y)


def move_rectangle():
    move_bottom()
    move_right()
    move_top()
    move_left()


def move_circle():
    r = 200
    for deg in range(0, 360):
        x = 400 + (r * math.cos(math.radians(deg)))
        y = 300 - (r * math.sin(math.radians(deg)))
        draw_boy(x, y)


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)


def draw_triangle_left():
    y = 70
    for x in range(20, 400, 5):
        y +=5
        draw_boy(x, y)


def draw_triangle_right():
    y = 450
    for x in range(400, 780, 5):
        y -= 5
        draw_boy(x, y)


def draw_triangle_bottom():
    for x in range(780, 20, -5):
        draw_boy(x, 70)


def move_triangle():
    draw_triangle_left()
    draw_triangle_right()
    draw_triangle_bottom()


while True:
    move_rectangle()
    move_triangle()
    move_circle()


close_canvas()

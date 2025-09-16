from pico2d import *
import math

open_canvas()

boy = load_image('character.png')

def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.01)

def move_rectangle():
    # 위로 이동 (왼쪽 아래 -> 오른쪽 아래)
    for x in range(50, 750, 5):
        draw_boy(x, 550)
    # 오른쪽으로 이동 (오른쪽 아래 -> 오른쪽 위)
    for y in range(550, 50, -5):
        draw_boy(750, y)
    # 아래로 이동 (오른쪽 위 -> 왼쪽 위)
    for x in range(750, 50, -5):
        draw_boy(x, 50)
    # 왼쪽으로 이동 (왼쪽 위 -> 왼쪽 아래)
    for y in range(50, 550, 5):
        draw_boy(50, y)

def move_triangle():
    # 삼각형의 세 꼭짓점 좌표
    vertices = [(400, 550), (750, 50), (50, 50)]
    # 각 변을 따라 이동
    # 1번 변: 0 -> 1
    for t in range(0, 101):
        x = vertices[0][0] + (vertices[1][0] - vertices[0][0]) * t / 100
        y = vertices[0][1] + (vertices[1][1] - vertices[0][1]) * t / 100
        draw_boy(x, y)
    # 2번 변: 1 -> 2
    for t in range(0, 101):
        x = vertices[1][0] + (vertices[2][0] - vertices[1][0]) * t / 100
        y = vertices[1][1] + (vertices[2][1] - vertices[1][1]) * t / 100
        draw_boy(x, y)
    # 3번 변: 2 -> 0
    for t in range(0, 101):
        x = vertices[2][0] + (vertices[0][0] - vertices[2][0]) * t / 100
        y = vertices[2][1] + (vertices[0][1] - vertices[2][1]) * t / 100
        draw_boy(x, y)

def move_circle():
    r = 200
    for deg in range(0, 360, 2):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)

try:
    while True:
        move_rectangle()
        move_triangle()
        move_circle()
except KeyboardInterrupt:
    pass
finally:
    close_canvas()

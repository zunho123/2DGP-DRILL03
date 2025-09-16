from pico2d import *
import math

open_canvas()
boy = load_image('character.png')
grass = load_image('grass.png')

def draw_always(x: float, y: float):
    clear_canvas_now()
    grass.draw_now(400, 30)
    boy.draw_now(x, y)
    delay(0.01)

def move_right():
    for x in range(400, 780, 5):
        draw_always(x, 90)

def move_up():
    for y in range(90, 570, 5):
        draw_always(780, y)

def move_left():
    for x in range(780, 20, -5):
        draw_always(x, 570)

def move_down():
    for y in range(570, 90, -5):
        draw_always(20, y)

def move_ractangle():
    move_right()
    move_up()
    move_left()
    move_down()

def move_xy(x0, y0, x1, y1, per_frame=5):
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    steps = max(1, int(dist / per_frame))
    for i in range(steps + 1):
        t = i / steps
        x = x0 + dx * t
        y = y0 + dy * t
        draw_always(x, y)

def move_triup():
    left_x = 400
    right_x = 780
    base_y = 90
    base = right_x - left_x
    hei = (math.sqrt(3)/2) * base
    con_x = (left_x + right_x) / 2
    con_y = base_y + hei
    move_xy(780, 90, con_x, con_y, per_frame=5)

def move_tridown():
    left_x = 400
    right_x = 780
    base_y = 90
    base = right_x - left_x
    hei = (math.sqrt(3) / 2) * base
    con_x = (left_x + right_x) / 2
    con_y = base_y + hei
    move_xy(con_x, con_y, left_x, base_y, per_frame=5)

def move_triangle():
    move_right()
    move_triup()
    move_tridown()

def move_circle():
    r = 210
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_always(x, y)

while True:
    move_ractangle()

    move_triangle()

    move_circle()

close_canvas()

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

def move_triup():

def move_tridown():
    pass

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

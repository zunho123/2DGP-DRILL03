from pico2d import *
import math

open_canvas()
boy = load_image('character.png')

def move_ractangle():
    print("MOVE_RACTANGLE")

def move_triangle():
    print("MOVE_TRIANGLE")

def move_circle():
    r = 210
    for deg in range(0, 360):
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        clear_canvas_now()
        boy.draw_now(x, y)
        delay(0.01)

while True:
    move_ractangle()

    move_triangle()

    move_circle()

close_canvas()

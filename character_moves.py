from pico2d import *

open_canvas()
boy = load_image('character.png')

def move_ractangle():
    print("MOVE_RACTANGLE")

def move_triangle():
    print("MOVE_TRIANGLE")

def move_circle():
    print("MOVE_CIRCLE")

    clear_canvas_now()
    boy.draw_now(400, 300)
    delay(0.01)

while True:
    move_ractangle()

    move_triangle()

    move_circle()

close_canvas()

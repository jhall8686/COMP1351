import dudraw as dd
from random import randint
x = 0.05
y = 0.05
vx = 0.01
vy = 0.0067
r = 0.1
x = r
y = r
dd.set_pen_color_rgb(randint(0,255),randint(0,255),randint(0,255))
while True:

    dd.clear(dd.BLACK)
    
    x=x+vx
    y=y+vy
    if x >= 1-r:
        vx = -vx
        dd.set_pen_color_rgb(randint(0,255),randint(0,255),randint(0,255))
    if y >= 1-r:
        vy = -vy
        dd.set_pen_color_rgb(randint(0,255),randint(0,255),randint(0,255))
    if x <= r:
        vx = -vx
        dd.set_pen_color_rgb(randint(0,255),randint(0,255),randint(0,255))
    if y <= r:
        vy = -vy
        dd.set_pen_color_rgb(randint(0,255),randint(0,255),randint(0,255))
    dd.filled_square(x,y,r)
    dd.show(15)
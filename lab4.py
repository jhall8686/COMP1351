import dudraw as dd
#Q1
"""
dd.set_canvas_size(400,400)
dd.clear()
dd.set_pen_color(dd.MAGENTA)
for i in range(1,10,2):
    dd.filled_circle(i/10,0.1,0.1)
    dd.filled_circle(0.7,i/10,0.1)
dd.show(float('inf'))
"""
"""
dd.set_canvas_size(400,400)
dd.clear(dd.LIGHT_GRAY)
dd.set_pen_color(dd.BLUE)
for i in range(0,11):
    dd.line(0.5,1,i/10,0)
dd.show(float('inf'))
"""
#Q2
"""
for i in range(0,10):
    print(f"{i+1} Colorado!")
print("Ready or not, here I come!")
"""
#Q3
"""
from random import random

dd.set_canvas_size(750,500)
dd.set_x_scale(0,750)
dd.set_y_scale(0,500)

for i in range(4000):
    x = random() * 750
    y = random() * 500
    if x <= 0.4 * 750:
        dd.set_pen_color_rgb(58,134,85)
    elif y <= 0.5 * 500:
        dd.set_pen_color_rgb(214,48,52)
    else:
        dd.set_pen_color_rgb(247,211,75)
    dd.filled_circle(x,y,10)
    dd.set_pen_color(dd.BLACK)
    dd.circle(x,y,10)
    dd.show(10)
dd.show(float('inf'))
"""
#Q6
for i in range(3, 20):
    if i % 2 == 0:
        print(f'{i} even')
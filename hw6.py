from random import random
from random import randint
import dudraw as dd

#dudraw customizations
r,g,b = randint(0,255),randint(0,255),randint(0,255)
dd.set_canvas_size(500,500)
dd.set_pen_color_rgb(r,g,b)
dd.set_pen_width(0.005)
#initialize lists
x_pts = []
y_pts = []
#store 10 random pts in the lists
for i in range(30):
    x_pts.append(random())
    y_pts.append(random())

for j in range(-1,len(x_pts)-1):
    r,g,b = randint(0,255),randint(0,255),randint(0,255)
    dd.set_pen_color_rgb(r,g,b)
    dd.line(x_pts[j],y_pts[j],x_pts[j+1],y_pts[j+1])
dd.show(float("inf"))
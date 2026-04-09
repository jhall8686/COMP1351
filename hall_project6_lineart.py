"""
Creates random animated lines connected to each other that bounce off of the walls of the canvas.
File Name: hall_project6_lineart.py
Date: 10/18/23
Course: COMP1351
Assignment: Use lists and dudraw to make animated lineart
Collaborators: Dr. Reardon for english outline of program objective
Internet Sources: NONE
"""
from random import random
from random import randint
import dudraw as dd

#dudraw customizations
r,g,b = randint(0,255),randint(0,255),randint(0,255) #background colors
dd.set_canvas_size(500,500)
dd.set_pen_color(dd.RED)
dd.clear_rgb(r,g,b)
dd.set_pen_width(0.005)
#initialize lists
x_pts = []
y_pts = []
#store 10 random pts in the lists
for i in range(10):
    x_pts.append(random())
    y_pts.append(random())
#velocities for each pt in x and y direction
x_vels = [0.01,0.02,0.01,0.02,0.01,0.01,0.02,0.01,0.02,0.01]
y_vels = [0.03,0.01,0.02,0.02,0.01,0.01,0.02,0.03,0.02,0.02]
def drawLines():
    for i in range(1000):
        #background color (if you want it to change)
        #r,g,b = randint(0,255),randint(0,255),randint(0,255)
        dd.clear_rgb(r,g,b)
        for j in range(-1,len(x_pts)-1):
            dd.line(x_pts[j],y_pts[j],x_pts[j+1],y_pts[j+1])
            x_pts[j] += x_vels[j]
            y_pts[j] += y_vels[j]
            if x_pts[j] >= 1:
                x_vels[j] = -x_vels[j]
            if x_pts[j] <= 0:
                x_vels[j] = -x_vels[j]
            if y_pts[j] >= 1:
                y_vels[j] = -y_vels[j]
            if y_pts[j] <= 0:
                y_vels[j] = -y_vels[j]
        dd.show(24)
    dd.show(float('inf'))

if __name__ == '__main__':
    drawLines()
"""
Drawing Program that draws a mountain range with a tree in any position and scale.
File Name: hall_project5_illusion.py
Date: 10/12/23
Course: COMP1351
Assignment: Create an optical illusion using python and dudraw
Collaborators: Dr. Reardon for illusions to imitate
Internet Sources: NONE
"""

import dudraw as dd

#width and height of the rectangles
w = 1/15
h = 1/14

#Draws the cafe tile illusion
def drawIllusion()->None:
    dd.set_canvas_size(800,500)
    dd.clear(dd.LIGHT_GRAY)
    for j in range(int(1/h)):
        dd.set_pen_width(0.0)
        for i in range(int(1/w+1)):
            if i % 2 == 0:
                dd.set_pen_color(dd.WHITE)
            else:
                dd.set_pen_color(dd.BLUE)
            if j % 2 == 0:
                dd.filled_rectangle(i*w,(j+0.5)*h,w/2,h/2)
            else:
                dd.filled_rectangle((i+0.5)*w,(j+0.5)*h,w/2,h/2)
        dd.set_pen_width(0.005)
        dd.set_pen_color(dd.GRAY)
        dd.line(0,j*h,1,j*h)
    dd.show(float('inf'))

if __name__ == '__main__':
    drawIllusion()
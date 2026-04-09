"""
Drawing Program that draws a mountain range with a tree in any position and scale.
File Name: hall_project3_scalable_drawing.py
Date: 9/29/2023 
Course: COMP1351
Assignment: Create a scalable drawing using python and dudraw
Collaborators: Dr. Reardon for test programs
Internet Sources: NONE
"""
import dudraw as dd

"""
NOTE: I have commented out some segments because they functioned in a way that
made them impossible to scale effectively (i.e. the import of random() and the stars I used the function for, which would either 
be too clumped together or they wouldn't be in the right spot in reference to the scaled down drawing). I wanted to leave
it there instead of altogether deleting it (like I did for the automatic canvas setup I had in the function
which conflicted with the instructions for the assignment) because it technically does still work it just
doesn't add much and looks kinda weird.
"""

##from random import random

#drawing function

#params: left x, bottom y, width of drawing, height of drawing
def drawScene(x,y,w,h):
    #randomly generated stars
    '''
    dd.set_pen_color(dd.WHITE)
    for i in range(0,100):
        dd.filled_circle(w*random(),h*random(),w*0.003)
    '''
    #mountains
    dd.set_pen_color(dd.DARK_GRAY)
    dd.filled_triangle(w*0+x,h*0.3+y,w*1+x,h*0.3+y,w*0.5+x,h*0.8+y)
    
    dd.set_pen_color_rgb(96,96,96)
    dd.filled_triangle(x+w*0.3,y+h*0.7,x+w*0,y+h*0.4,x+w*1,y+h*0.15)
    dd.filled_quadrilateral(x+w*0,y+h*0,x+w*0,y+h*0.4,x+w*1,y+h*0.3,x+w*1,y+h*0)
    
    dd.set_pen_color(dd.GRAY)
    dd.filled_triangle(x+w*0,y+h*0,x+w*0.7,y+h*0,x+w*0,y+h*0.6)
    
    dd.set_pen_color_rgb(156,156,156)
    dd.filled_triangle(x+w*1,y+h*0,x+w*1,y+h*0.7,x+w*0.3,y+h*0)

    #moon
    dd.set_pen_color_rgb(236,236,196)
    dd.filled_ellipse(x+w*0.75,y+h*0.8,w*0.15,h*0.15)

    #tree
    dd.set_pen_color_rgb(118,83,0)
    dd.filled_rectangle(x+w*0.75,y+h*0.35,w*0.03,h*0.175)
    
    dd.set_pen_color_rgb(0,108,0)
    dd.filled_triangle(x+w*0.6,y+h*0.3,x+w*0.9,y+h*0.3,x+w*0.75,y+h*0.5)
    dd.filled_triangle(x+w*0.65,y+h*0.4,x+w*0.85,y+h*0.4,x+w*0.75,y+h*0.55)
    dd.filled_triangle(x+w*0.7,y+h*0.5,x+w*0.8,y+h*0.5,x+w*0.75,y+h*0.575)

if __name__ == "__main__":
    dd.set_canvas_size(200, 200)
    dd.clear_rgb(212,212,255)
    # Draw four copies of my drawing at different locations and with different sizes
    drawScene(0,0,1,1)
    dd.show(float('inf'))
    
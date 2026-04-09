"""
Draws a greyscale elevation map from a file that contains elevation values.
File Name: hall_project9_elevationmap.py
Date: 11/17/23
Course: COMP1351
Assignment: Use 2D lists, dudraw and File I/O to make an elevation map.
Collaborators: NONE
Internet Sources: I peeked at StackOverflow to look at potential ways to make the max function faster, but
nothing I found would have been within the scope of this course so I stuck with my slowish version.
"""

import dudraw as dd

elevations = []

#initializes the list using the file
with open("CO_elevations_feet.txt","r") as elev:
    for line in elev:
        row = line.strip().split(" ")
        elevations.append(row)
print(elevations)
#iterates through list and finds the maximum elevation (very slow, maybe could be improved on)
"""
elevs: 2D list of strings
return: integer (max)
"""
def maxElev(elevs:list[list[str]])->int:
    maximum = 0
    for row in elevs:
        for i in row:
            if int(i) > maximum:
                maximum = int(i)
    return maximum
print(maxElev(elevations))
#760 (x) by 560 (y)  (dimensions of elevations list)

#draws the elevation map
def drawMap()->None:
    #x,y: allows for placing elevations in the correct places ((0,0) is in a different place in the list than on a dudraw canvas)
    #max: allows calling maxElev() only once (again, it's very slow. There's probably a better way to do this.)
    x = 0
    y = 0
    max = maxElev(elevations)

    #initializes the dudraw canvas in the same dimensions as the list
    dd.set_canvas_size(760,560)
    dd.set_x_scale(0,760)
    dd.set_y_scale(0,560)
    
    #draws each pixel on the map
    for row in elevations:
        x = 0
        for i in row:
            #converts the elevation into a number between 0 and 255 using the max value, then sets that to the color
            color = int((int(i) * (255/max))//1)
            dd.set_pen_color_rgb(color,color,color)
            #finds fourteeners and marks them (i know this is extra but i like it)
            if int(i) >= 14000:
                dd.set_pen_color(dd.GREEN)
                dd.filled_circle(x+0.5,560-y-0.5,3)
            #draws pixels
            dd.filled_quadrilateral(x,560-y,x+1,560-y,x+1,559-y,x,559-y)
            x += 1
        y += 1
    dd.show(50)

#Draws the elevation number when the mouse is clicked.
def drawElev()->None:
    while True:
        if dd.mouse_clicked() == True:
            dd.set_pen_color(dd.WHITE)
            dd.filled_rectangle(740,10,20,10)
            dd.set_pen_color(dd.BLACK)
            dd.text(740,10,elevations[560-int(dd.mouse_y())][int(dd.mouse_x())])
        dd.show(50)
        #exits the fn if a key is pressed
        if len(dd.keys_pressed()) != 0:
            break



drawMap()
drawElev()
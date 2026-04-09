import dudraw as dd
#function defs for images
def drawMountains(x,y,w,h):
    #sky
    dd.set_pen_color_rgb(0,0,45)
    dd.filled_rectangle(x+w*0.5,y+h*0.5,w*0.5,h*0.5)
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
def drawBeach(x,y,w,h):
    #draw sky
    dd.set_pen_color_rgb(255, 150, 100)
    dd.filled_rectangle(x+w*0.5,y+h*0.5,w*0.5,h*0.5)
    #draw sun
    dd.set_pen_color_rgb(255,89,0)
    dd.filled_ellipse(x+w*0.5,y+h*0.5,w*0.3,h*0.3)
    #draw beach
    dd.set_pen_color_rgb(255, 225, 117)
    dd.filled_rectangle(x+w*0.5, y+h*0.25, w*0.5, h*0.25)
    #draw ocean
    dd.set_pen_color_rgb(117, 223, 255)
    dd.filled_rectangle(x+w*0.5, y+h*0.5,w*0.5,h*0.1)
    dd.filled_ellipse(x+w*0.5,y+h*0.4,w*0.5,h*0.05)
def drawBackground():
    if mob:
        drawMountains(0,0,1,1)
    else: 
        drawBeach(0,0,1,1)

#original x/y positions
x, y = 0.1,0.1

#x/y velocities
vx,vy = 0.01,0.011

#size of the bouncing object
r = 0.2

#Tells the program whether to draw mountains or beach first
mob = True

#initializes the canvas
dd.set_canvas_size(500,500)
drawBackground()

#animation while loop:
#switches image every time object hits a wall
while True:
    drawBackground()
    x+=vx
    y+=vy
    if x < 0:
        vx = -vx
        mob = not mob
        drawBackground()
    if y < 0:
        vy = -vy
        mob = not mob
        drawBackground()
    if x >= 1-r:
        vx = -vx
        mob = not mob
        drawBackground()
    if y >= 1-r:
        vy = -vy
        mob = not mob
        drawBackground()
    if mob:
        drawMountains(x,y,r,r)
    else:
        drawBeach(x,y,r,r)
    dd.show(15)


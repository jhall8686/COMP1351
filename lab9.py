import dudraw as dd

def draw_car(x: float, y: float, w: float, h: float)->None:
    """
    Draw a little red VW beetle. (x,y) is the lower left-hand
    corner, while w and h give the width and height of the car.
    """
    dd.set_pen_color(dd.RED) # red body of car
    dd.filled_elliptical_sector(x+w/2, y+h*0.1, w/2, h*0.6, 0, 180)
    dd.filled_elliptical_sector(x+w/2, y+h*0.5, w/3, h*0.5, 0, 180)
    dd.set_pen_color(dd.WHITE) # white for the wheels
    dd.filled_ellipse(x+w*0.15, y+h*0.1, w*0.1, h*0.1)
    dd.filled_ellipse(x+w*0.85, y+h*0.1, w*0.1, h*0.1)
    dd.set_pen_color(dd.BLACK) # black outline of wheels
    dd.ellipse(x+w*0.15, y + h*0.1, w*0.1, h*0.1)
    dd.ellipse(x+w*0.85, y + h*0.1, w*0.1, h*0.1)

#creating the animation
x,y,w,h = 0,0,0.3,0.3
v = 0.01
dd.set_canvas_size(500,500)
while True:
    dd.clear()
    draw_car(x,y,w,h)
    x+=v
    if x >= 1:
        x = -w
    dd.show(20)

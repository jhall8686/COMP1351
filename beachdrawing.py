import dudraw as dd

def drawBeach(x,y,w,h):
    #draw sky
    dd.set_pen_color_rgb(255, 150, 100)
    dd.filled_rectangle(x+w*0.5,y+h*0.5,w*0.5,h*0.5)
    
    dd.set_pen_color_rgb(255,89,0)
    dd.filled_ellipse(x+w*0.5,y+h*0.5,w*0.3,h*0.3)
    dd.set_pen_color_rgb(255, 225, 117)
    dd.filled_rectangle(x+w*0.5, y+h*0.25, w*0.5, h*0.25)

    dd.set_pen_color_rgb(117, 223, 255)
    dd.filled_rectangle(x+w*0.5, y+h*0.5,w*0.5,h*0.1)

if __name__ == '__main__':
    drawBeach(0,0,1,1)
    dd.show(1000)
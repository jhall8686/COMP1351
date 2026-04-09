import dudraw as dd

dd.set_canvas_size(600,600)

# CONSTANTS #
tickSpeed = 20
tickSpeedms = tickSpeed*0.001
a_x = 0
a_y = -0.4
v_x = 0.02
v_y = 0.001
_x = 0
_y = 0

# VARIABLE FNS #


def pos(t, p, v, a):
    return p + v*t + 0.5*a*t**2


def projMotion(r):
        t=0
        x=r
        y=r+0.5
        v_x = 0.05
        v_y = 0.1
        while  True:
            ##if y <= r:
            #    v_y = -v_y
            #print("y velocity: " + str(v_y))
            dd.clear()
            dd.filled_circle(x,y,r)

            x+= pos(t,_x,v_x,a_x)
            print("x: " +str(x))

            y+= pos(t,_y,v_y,a_y)
            #print("y: "+ str(y))

            t += tickSpeedms
            dd.show(tickSpeed)
            if x >= 1-r or x <= r:
                 v_x=-v_x
            if y > 1-r or y < r:
                 v_y = -v_y
            
             
        
                 
        

if __name__ == "__main__":
    projMotion(0.05)
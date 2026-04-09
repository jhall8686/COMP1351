import dudraw as dd
from math import radians
from math import sin
from math import cos
theta = 5
flip = True

for i in range (0,360,theta):
    dd.line(0.5,0.5,0.5+cos(radians(i)),0.5+sin(radians(i)))
    dd.show(5)
dd.set_pen_color(dd.RED)
dd.circle(0.2,0.5,0.175)
dd.square(0.8,0.5,0.175)
dd.show(10000)

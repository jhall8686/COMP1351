import dudraw as dd

dd.set_canvas_size(500)
dd.set_x_scale(0,20)
dd.set_y_scale(0,20)
dd.clear(dd.BOOK_LIGHT_BLUE)
for i in range(10):
    for j in range(i,19-i):
        dd.set_pen_color(dd.BLUE)
        dd.filled_circle(1+j,10.5+i,.5)
        dd.set_pen_color(dd.MAGENTA)
        dd.filled_circle(1+j,9.5-i,.5)
dd.show(5000)

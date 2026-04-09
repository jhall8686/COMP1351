import dudraw as dd

dd.set_canvas_size(500,500)
dd.clear()
for i in range(0,10):
    if i%2 == 0:
        dd.set_pen_color(dd.RED)
    else:
        dd.set_pen_color(dd.GREEN)
    dd.line(0,0.5,1,i/9)
    dd.show(10)
dd.show(10000)
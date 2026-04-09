import dudraw as dd

dd.set_canvas_size(600,600)

while True:
    if dd.mouse_is_pressed():
        dd.filled_circle(dd.mouse_x(),dd.mouse_y(),0.15)
    dd.show(50)

import dudraw as dd

#initializing 2D list
clicks = []

for i in range(12):
    row = []
    for j in range(10):
        row.append(0)
    clicks.append(row)

#initializing canvas
dd.set_canvas_size(500,600)
dd.set_x_scale(0,10)
dd.set_y_scale(0,12)

#draws the black lines that make up the game board
def drawLines():
    dd.set_pen_color(dd.BLACK)
    for i in range(1,10):
        dd.line(i,0,i,12)
    for j in range(1,12):
        dd.line(0,j,10,j)

#draws the numbers currently in clicks
def drawNumbers():
    for i in range(len(clicks)):
        for j in range(len(clicks[i])):
            dd.text(j+.5,i+.5,str(clicks[i][j]))


#Runs the game
def clicker():
    drawLines()
    drawNumbers()
    while True:
        if dd.mouse_clicked() == True:
            clicks[int(dd.mouse_y()//1)][int(dd.mouse_x()//1)] += 1
            dd.clear()
            drawLines()
            drawNumbers()
        dd.show(20)
        if 'q' in dd.keys_pressed() or 'Q' in dd.keys_pressed():
            break


if __name__ == '__main__':
    clicker()
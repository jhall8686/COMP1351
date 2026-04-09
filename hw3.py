import dudraw as dd
import random as r
def para():
    dd.set_canvas_size(200,200)
    dd.clear_rgb(200,200,255)
    for i in range(0,12):
        dd.set_pen_color_rgb(i*22,0,0)
        dd.filled_circle((1/12)*i+(1/24),(1/12*i)**2+(1/24),1/24)
        dd.show(10)
    dd.show(float('inf'))

def randCircles():
    dd.set_canvas_size(500,500)
    for i in range(1000):
        dd.set_pen_color_rgb(r.randint(0,255),r.randint(0,255),r.randint(0,255))
        dd.filled_circle(r.random(),r.random(),1/20)
        dd.show(20)
    dd.show(float('inf'))

def multFacts(num):
    for i in range(11):
        print(f'{num} x {i} = {num*i}')

def roller():
    d = int(input("How many sides should the dice have? "))
    num = int(input("How many time should we roll? "))
    i = 0
    totalsum = 0
    while i < num:
        sum = r.randint(1,d) + r.randint(1,d)
        totalsum += sum
        i+=1
        avg = totalsum//i
        print(f"Rolling two {d}-sided dice... sum is {sum}, running average is {avg}")
    



if __name__ == '__main__':
    #para()
    #randCircles()
    #multFacts(18)
    roller()
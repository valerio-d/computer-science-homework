import turtle
import random

t = turtle.Turtle()
sc = turtle.Screen()

sc.setup(width=1000, height=1000)
t.speed(0)
t.left(90)
t.penup()
t.goto(0, -100)
t.pendown()

colors = ["red","orangered","orange","gold","yellow","yellowgreen","green","turquoise","cyan","deepskyblue","blue","darkblue","purple","magenta","deeppink"]

i = 0

def magic_spiral(size):
    global i
    
    if size > 1:
        t.width(size)
        t.color(colors[i])
        t.forward(size)
        t.left(30)
        
        i += 1
        if i == 14:
            i=0

        magic_spiral(size - 0.5)

magic_spiral(100)

turtle.done()
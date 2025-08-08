import turtle
from turtle import *

screen = Screen()
tim = Turtle()


def move_f():
    tim.forward(50)


def move_b():
    tim.backward(50)


def turn_l():
    tim.left(10)


def turn_r():
    tim.right(10)

def clear():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()


screen.listen()
screen.onkey(key="w", fun=move_f)
screen.onkey(key="s", fun=move_b)
screen.onkey(key="d", fun=turn_r)
screen.onkey(key="a", fun=turn_l)
screen.onkey(key="c", fun=clear)
turtle.mainloop()

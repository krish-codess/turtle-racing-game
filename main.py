import turtle
from random import *
from turtle import *

is_race_on = False
screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput(title="Place Your Bet", prompt="Type the colour you want to place your bet on")
turtle_colours = ["Red", "Blue", "Green", "Orange", "Purple", "Black"]
y_positions = [70, 40, 10, -20, -50, -80]
all_turtles = []

for turtles in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(turtle_colours[turtles])
    new_turtle.penup()
    new_turtle.goto(x=-230, y=y_positions[turtles])
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            is_race_on = False
            winning_colour = turtle.pencolor()
            if winning_colour == user_bet:
                print(f"YAY! {winning_colour} won.")
            else:
                print(f"OHNO! {winning_colour} won.")
        rand_distance = randint(0,10)
        turtle.forward(rand_distance)




screen.exitonclick()

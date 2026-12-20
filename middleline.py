from turtle import Turtle
class Middle_line:
    def __init__(self) -> None:
        middle_line = Turtle()
        middle_line.hideturtle()
        middle_line.speed(0)
        middle_line.color("white")
        middle_line.penup()
        middle_line.goto(0, -350)
        middle_line.setheading(90)
        middle_line.pensize(3)
        for _ in range(12):
            middle_line.pendown()
            middle_line.forward(30)
            middle_line.penup()
            middle_line.forward(30)

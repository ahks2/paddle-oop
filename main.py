from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from middleline import Middle_line
import time
from scoreboard import Scoreboard


screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.tracer(0)
screen.listen()

scoreboard = Scoreboard()
ball = Ball()
paddle = Paddle()
middle_line = Middle_line()






screen.onkey(paddle.up_right, "Up")
screen.onkey(paddle.down_right, "Down")

screen.onkey(paddle.up_left, "w")
screen.onkey(paddle.down_left, "s")





while True:
    time.sleep(0.01)
    screen.update()
    ball.move()

    # Wall collision (top & bottom)
    if ball.ball.ycor() > 280 or ball.ball.ycor() < -280:
        ball.bounce_y()

    for segment in paddle.paddles_left:
        if (
            ball.ball.distance(segment) < 25 and
            -400 < ball.ball.xcor() < -360
        ):
            ball.bounce_x()
            break


    for segment in paddle.paddles_right:
        if (
            ball.ball.distance(segment) < 25 and
            360 < ball.ball.xcor() < 400
        ):
            ball.bounce_x()
            break


    # Left wall miss
    if ball.ball.xcor() < -390:
        scoreboard.right_point()
        ball.reset_position()

# Right wall miss
    if ball.ball.xcor() > 390:
        scoreboard.left_point()
        ball.reset_position()

    

screen.exitonclick()

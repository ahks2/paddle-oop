from turtle import Turtle


class Paddle():
    def __init__(self) -> None:
        self.paddles_right=[]
        self.paddles_left=[]
        self.paddle_left()
        self.paddle_right()
        self.right_head = self.paddles_right[0]
        self.left_head = self.paddles_left[0]

    def paddle_right(self):
        for x in range(5):
            paddle = Turtle()
            paddle.penup()
            paddle.shape("square")
            paddle.color("white")
            paddle.goto(380,x*20)
            self.paddles_right.append(paddle)


    def paddle_left(self):
        for x in range(5):
            paddle = Turtle()
            paddle.penup()
            paddle.shape("square")
            paddle.color("white")
            paddle.goto(-390,x*20)
            self.paddles_left.append(paddle)


    def up_right(self):
        if self.paddles_right[-1].ycor() < 290 :
            for segment in self.paddles_right:
                segment.sety(segment.ycor() + 20)
        else:
            pass

    def down_right(self):
        if self.paddles_right[-1].ycor()> -200:
            for segment in self.paddles_right:
                segment.sety(segment.ycor() - 20)
        else:
            pass

    def up_left(self):
        if self.paddles_left[-1].ycor()< 290:
            for segment in self.paddles_left:
                segment.sety(segment.ycor() + 20)
        else:
            pass

    def down_left(self):
        if self.paddles_left[-1].ycor()> -200:
            for segment in self.paddles_left:
                segment.sety(segment.ycor() - 20)
        else:
            pass

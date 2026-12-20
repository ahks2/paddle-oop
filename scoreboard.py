from turtle import Turtle

class Scoreboard :
    def __init__(self):
        self.score_right = 0
        self.score_left = 0


        self.scoreboardleft = Turtle()
        self.scoreboardleft.penup()
        self.scoreboardleft.color("white")
        self.scoreboardleft.setpos(-60,220)
        self.scoreboardleft.ht()

        self.scoreboardright = Turtle()
        self.scoreboardright.penup()
        self.scoreboardright.color("white")
        self.scoreboardright.setpos(60,220)
        self.scoreboardright.ht()
        self.scoreboardright.write(f"{self.score_right}", move=False, align='center', font=('Arial', 20, 'normal'))
        self.scoreboardleft.write(f"{self.score_left}", move=False, align='center', font=('Arial', 20, 'normal'))
        self.update_scoreboard()

    def update_scoreboard(self):
            self.scoreboardleft.clear()
            self.scoreboardright.clear()

            self.scoreboardleft.write(
                self.score_left,
                align="center",
                font=("Arial", 20, "normal")
            )

            self.scoreboardright.write(
                self.score_right,
                align="center",
                font=("Arial", 20, "normal")
            )

    
    def left_point(self):
        self.score_left += 1
        self.update_scoreboard()

    def right_point(self):
        self.score_right += 1
        self.update_scoreboard()

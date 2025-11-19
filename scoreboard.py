import turtle
from turtle import Turtle
ALIGN = 'center'
FONT = ('Arial', 12, 'normal')


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.updatescoreboard()


    def updatescoreboard(self):
        self.write(f"Scoreboard = {self.score}", move=False, align=ALIGN, font=FONT)

    def increase_score(self):
        self.score += 1
        self.clear()
        self.updatescoreboard()

    def gameover(self):
        self.goto(0,0)
        self.write(f"GAME OVER = {self.score}", move=True, align=ALIGN, font=FONT)

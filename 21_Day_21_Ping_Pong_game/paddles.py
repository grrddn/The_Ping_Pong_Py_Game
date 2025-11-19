from turtle import Screen, Turtle
import time


class Paddle(Turtle):
    def __init__(self, shape = "square", undobuffersize = 1000, visible = True, position = (0, 0)):
        super().__init__(shape, undobuffersize, visible)
        self.color("#ffeda2")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)
    
    def go_up(self):
        new_y = self.ycor() + 20
        if new_y < 220:
            self.goto(self.xcor(), new_y)
        else:
            pass
    
    def go_down(self):
        new_y = self.ycor() - 20
        if new_y > -250:
            self.goto(self.xcor(), new_y)
        else:
            pass
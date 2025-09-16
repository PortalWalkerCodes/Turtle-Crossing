import random
from turtle import Turtle


COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color(random.choice(COLORS))
        self.shape("square")
        self.shapesize(1, 2)
        self.setheading(180)
        self.goto(x=600, y=random.randint(a=-250, b=250))

    def move(self):
        self.forward(MOVE_INCREMENT)

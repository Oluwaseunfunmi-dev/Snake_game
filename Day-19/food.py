from turtle import Turtle
import random

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5,stretch_wid=0.5)
        self.color("blue")
        self.speed("fastest")
        self.refresh()

    def refresh(self):
        # Move food to random position within boundaries
        random_x = random.randint(-280, 280)  # Keeping some margin from screen edges
        random_y = random.randint(-280, 280)
        self.goto(random_x, random_y)

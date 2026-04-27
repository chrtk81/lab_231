import turtle

screen = turtle.Screen()
screen.bgcolor("white")
screen.setup(900, 700)

t = turtle.Turtle()
t.speed(0)
t.width(2)

class Petal:
    def __init__(self, color):
        self.color = color

    def draw(self, pen):
        pen.fillcolor(self.color)
        pen.begin_fill()

        for _ in range(2):
            pen.circle(40, 60)
            pen.left(120)

        pen.end_fill()

class Leaf:
    def __init__(self, color="lightgreen"):
        self.color = color
    def draw(self, pen, angle):
        pen.fillcolor(self.color)
        pen.begin_fill()
        pen.setheading(angle)
        for _ in range(2):
            pen.circle(25, 90)
            pen.left(90)
        pen.end_fill()

class Stem:
    def __init__(self, length):
        self.length = length
    def draw(self, pen):
        pen.color("black")
        pen.setheading(90)
        pen.forward(self.length)

class Flower:
    def __init__(self, x, y, petal_color, petals_count=6):
        self.x = x
        self.y = y
        self.petal = Petal(petal_color)
        self.leaf = Leaf()
        self.stem = Stem(120)
        self.petals_count = petals_count
    def draw(self, pen):
        pen.penup()
        pen.goto(self.x, self.y)
        pen.pendown()
        self.stem.draw(pen)

        pen.penup()
        pen.goto(self.x, self.y + 40)
        pen.pendown()
        self.leaf.draw(pen, 120)

        pen.penup()
        pen.goto(self.x, self.y + 40)
        pen.pendown()
        self.leaf.draw(pen, 0)

        pen.penup()
        pen.goto(self.x, self.y + 120)
        pen.pendown()
        for _ in range(self.petals_count):
            self.petal.draw(pen)
            pen.left(360 / self.petals_count)
        pen.penup()
        pen.goto(self.x, self.y + 110)
        pen.setheading(0)
        pen.pendown()
        pen.fillcolor("khaki")
        pen.begin_fill()
        pen.circle(8)
        pen.end_fill()

flowers = [
    Flower(-200, -250, "lavender"),
    Flower(0, -250, "lightblue"),
    Flower(100, -180, "lightcoral"),
    Flower(200, -250, "pink"),
    Flower(-100, -180, "darkslategray"),
]

for f in flowers:
    f.draw(t)

t.hideturtle()
turtle.done()


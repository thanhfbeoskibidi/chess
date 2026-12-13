import turtle
import random

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Christmas Tree")

pen = turtle.Turtle()
pen.speed(5)
pen.color("green")
pen.pensize(3)
pen.hideturtle() 
pen.penup() 
pen. goto(-50,100)
pen.pendown() 

for i in range(3):
    pen. forward(100) 
    pen. left(120)
    
pen.penup()
pen.goto(-60,30)
pen.pendown()

for i in range(3):
    pen.forward(120)
    pen.left(120)

pen.penup()
pen.goto(-75, -60)
pen.pendown()

for i in range(3):
    pen.forward(150)
    pen.left(120)
    
pen.penup() 
pen.goto(-20,-100)
pen.pendown() 
    
pen.color("brown")
pen.begin_fill()

for i in range(4):
    pen.forward(40)
    pen.left(90)

pen.end_fill()

pen.penup()
pen.goto(-18, 200)
pen.pendown()

pen.color("yellow")
pen.begin_fill() 

for i in range(5):
    pen.forward(40)
    pen.right(144)
    
pen.end_fill() 

pen.penup()

lights = [
    (0,160), (-15,145), (18,138),
    (-5,125), (30,118), (-28,108),
    (-12,95), (15,88), (-25,75),
    (22,65), (-40,48), (5,45),
    (35,30), (-18,20), (20,5),
    (-48,-10), (0,-18), (42,-25),
    (-25,-40), (18,-48)
]

colors = ["blue", "red", "yellow", "orange",]

for i, (x, y) in enumerate(lights):
    pen.goto(x, y)
    pen.dot(12, colors[i % 4])
    
snow = turtle.Turtle()
snow.hideturtle()
snow.penup()
snow.speed(0)

flakes = []

def add_snow():
    x = random.randint(-300, 300)
    y = random.randint(-250,300)
    size = random.randint(2, 5)
    speed = random.uniform(1, 4)

    flakes.append([x, y, size, speed])


def create_snow():
    add_snow()
    screen.ontimer(create_snow, 100)


def snowfall():
    snow.clear()

    for flake in flakes:
        flake[1] -= flake[3]

        if flake[1] < -300:
            flake[1] = 300
            flake[0] = random.randint(-300, 300)

        snow.goto(flake[0], flake[1])
        snow.dot(flake[2], "white")

    screen.ontimer(snowfall, 30)


create_snow()
snowfall()

turtle.done()

turtle.done()

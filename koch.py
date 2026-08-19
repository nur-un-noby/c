import turtle
import time

t = turtle.Turtle()
t.speed(0)
t.hideturtle()


def koch(length, level):
    if level == 0:
        t.forward(length)
        time.sleep(0.02)
        return
    length = length/3
    koch(length, level-1)
    t.left(60)
    koch(length, level-1)
    t.right(120)
    koch(length, level-1)
    t.left(60)
    koch(length, level-1)


t.penup()
t.goto(-150, 40)
t.setheading(0)
t.pendown()

for i in range(3):
    koch(300, 4)
    t.right(120)
    time.sleep(0.002)

turtle.done()

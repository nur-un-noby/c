import turtle
import time

screen = turtle.Screen()
screen.title("dda straight line")
screen.setup(1000, 800)
screen.setworldcoordinates(-500, -400, 500, 400)

t = turtle.Turtle()
t.speed(0)
t.penup()
t.hideturtle()

t.color("black")
t.pensize(1)
t.penup()
t.goto(-400, 0)
t.pendown()
t.goto(400, 0)
t.penup()
t.color("black")
t.goto(0, -500)
t.pendown()
t.goto(0, 500)

x1, y1 = -250, -150
x2, y2 = 250, 150

dx = abs(x2-x1)
dy = abs(y2-y1)

step = max(dx, dy)

x = x1
y = y1

x_inc = dx/step
y_inc = dy/step

for i in range(step + 1):
    t.penup()
    t.goto(round(x), round(y))
    t.dot(4)

    x = x+x_inc
    y = y+y_inc
    time.sleep(0.01)
turtle.done()

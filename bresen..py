import turtle
import time

screen = turtle.Screen()
screen.title("line drawingg")
screen.setup(1000, 800)
screen.setworldcoordinates(-500, -400, 500, 400)

t = turtle.Turtle()
t.speed(0)
t.penup()
t.hideturtle()

t.pencolor("Black")
t.pensize(1)
t.penup()
t.goto(-500, 0)
t.pendown()
t.goto(500, 0)
t.penup()
t.pencolor("Black")
t.pensize(1)
t.goto(0, -400)
t.pendown()
t.goto(0, 400)
t.penup()

x1, y1 = -250, -150
x2, y2 = 250, 150

dx = abs(x2-x1)
dy = abs(y2-y1)

x = x1
y = y1

p = 2*dx-dy

t.penup()
t.goto(x, y)
t.dot(4, "red")

for i in range(dx):
    x = x+1
    if p < 0:
        p = p+2*dy
    else:
        y = y+1
        p = p+2*dy-2*dx
    t.goto(x, y)
    t.dot(4)
    time.sleep(0.001)
turtle.done()

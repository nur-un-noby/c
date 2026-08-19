import turtle
import time
import math

screen = turtle.Screen()
screen.title("Transformation")
screen.setup(1000, 800)
screen.setworldcoordinates(-500, -400, 500, 400)

t = turtle.Turtle()
t.speed(0)
t.penup()
t.hideturtle()


def draw_shape(points, color):
    t.pencolor(color)
    t.pensize(3)
    t.penup()
    for i, (x, y) in enumerate(points):
        t.goto(x, y)
        t.dot(4, color)
        if i == 0:
            t.pendown()
        else:
            t.goto(x, y)
    t.goto(points[0])
    screen.update()


t.pencolor("grey")
t.pensize(1)
t.penup()
t.goto(-500, 0)
t.pendown()
t.goto(500, 0)
t.penup
t.pencolor("grey")
t.pensize(1)
t.penup()
t.goto(0, -400)
t.pendown()
t.goto(0, 400)
t.penup()
t.pencolor("grey")
t.pensize(1)
t.penup()
t.goto(-400, -400)
t.pendown()
t.goto(400, 400)
t.penup()


def translation(x, y, tx, ty):
    return x+tx, y+ty


def rotation(x, y, angle_deg, cx, cy):
    angle_rad = math.radians(angle_deg)
    sin_a, cos_a = math.sin(angle_rad), math.cos(angle_rad)
    x -= cx
    y -= cy
    x_new, y_new = x*cos_a-y*sin_a, x*sin_a+y*cos_a
    return x_new+cx, y_new+cy


def scaling(x, y, sx, sy, cx, cy):
    x -= cx
    y -= cy
    x_new = x*sx
    y_new = y*sy
    return x_new+cx, y_new+cy


print("Enter the transformation values:")
tx = float(input("Translation X : "))
ty = float(input("Translation Y : "))
rot_angle = float(input("Rotation Angle in degrees : "))
sx = float(input("Scaling X factor : "))
sy = float(input("Scaling Y factor : "))


original = [(-40, -40), (40, -40), (0, 60)]
base_x, base_y = 0, 0
triangle = [(base_x+x, base_y+y) for x, y in original]
draw_shape(triangle, "black")
time.sleep(1.5)

translated = [translation(x, y, 200, 0) for x, y in triangle]
draw_shape(translated, "blue")
time.sleep(1.5)

cx = sum(p[0] for p in translated)/3
cy = sum(p[1] for p in translated) / 3

rotated = [rotation(x, y, 45, cx, cy) for x, y in translated]
draw_shape(rotated, "red")
time.sleep(1.5)

scaled = [scaling(x, y, 1.5, 1.5, cx, cy) for x, y in rotated]
draw_shape(scaled, "purple")

screen.exitonclick()

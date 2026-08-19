import turtle
import time

screen = turtle.Screen()
screen.setup(1000,800)
screen.tracer(0)
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def axes():
	t.penup(); t.pensize(2);t.pencolor("black");
	t.goto(-300,0); t.pendown(); t.goto(300,0);
	t.penup(); t.goto(298,2); t.write("X", font=("Arial",12,"normal")); t.goto(-296, 2); t.write("X'", font = ("Arial", 12, "normal"))

	
	t.penup(); t.pensize(2); t.pencolor("Black"); t.goto(0,-300); t.pendown();t.goto(0, 300); t.penup(); 
	t.goto(2,-305);t.write("Y'", font= ("Aria", 12, "normal"));
	t.goto(2,300);t.write("Y", font= ("Aria", 12, "normal")); 

def dda(x1,y1,x2,y2,color):
	dx = x2-x1
	dy = y2-y1
	steps = max (abs(dx), abs(dy))
	x_inc = dx/steps
	y_inc = dy/steps
	x = (x1)
	y= (y1)
	for _ in range(steps+1):
		t.penup(); t.pencolor(color); t.pensize(10); t.goto(round(x),round(y)); t.dot(4)
		time.sleep(0.01)
		screen.update()
		x = x+x_inc
		y = y+y_inc
	

axes()
screen.update()

dda(-100,100,250,-50,"red")
turtle.exitonclick()
turtle.done()

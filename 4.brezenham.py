import turtle

#screen 
screen = turtle.Screen()
screen.setup(1000,800)
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

#Draw axis
def axes():
	t.penup(); t.pencolor("gray"); t.goto(-300, 0); t.pendown(); t.goto(300,0); t.penup(); t.goto(290,2); t.write("X", font=("Arial", 12,"normal"))
	t.penup(); t.pencolor("gray"); t.goto(0, -300); t.pendown(); t.goto(0,300); t.penup(); t.goto(2,290); t.write("Y", font=("Arial", 12,"normal"))
	#screen.update()
	#screen.exitonclick()
	#turtle.done()

def brezenham_algorithm(x1,y1,x2,y2, color,a,b):
	dx = abs(x1-x2)
	dy = abs(y1-y2)
	sx = 1 if x2>x1 else -1
	sy = 1 if y2>y1 else -1
	x,y = x1,y1
	t.penup(); t.goto(x-10,y+10);t.pendown(); t.write(a, font=("Arial", 10, "normal"))
	t.pencolor(color)
	
	if dx>dy:
		p = 2*dy-dx
		for _ in range(int(dx)+1):
			t.penup(); t.goto(x,y); t.pendown(); t.dot(2)
			if(p>=0):
				y+=sy
				p -= 2*dx
			x+=sx
			p+=2*dy
	else:
		p = 2*dx-dy
		for _ in range(int(dy)+1):
			t.penup(); t.goto(x,y); t.pendown(); t.dot(2)
			if (p>=0):
				x+= sx
				p-=2*dy
			y+=sy
			p+=2*dx
	t.penup(); t.goto(x+10,y+10);t.pendown(); t.write(b, font=("Arial", 10, "normal"))
	
axes()
brezenham_algorithm(-300,-200,300,200, "green","A","B")
brezenham_algorithm(-100,100,100,100, "blue", "C", "D")
screen.update()
screen.exitonclick()
turtle.done()

import turtle

# ১. ক্লিপিং উইন্ডোর সীমানা (বক্স)
X_MIN, X_MAX = -100, 300
Y_MIN, Y_MAX = -50, 200

# ২. অঞ্চল কোড (Region Codes)
INSIDE, LEFT, RIGHT, BOTTOM, TOP = 0, 1, 2, 4, 8

# ৩. বিন্দুর অবস্থান বের করার ফাংশন
def get_code(x, y):
    code = INSIDE
    if x < X_MIN: code |= LEFT
    elif x > X_MAX: code |= RIGHT
    if y < Y_MIN: code |= BOTTOM
    elif y > Y_MAX: code |= TOP
    return code

# ৪. লাইন আঁকার ফাংশন
def draw_line(x1, y1, x2, y2, color, size=1):
    t.penup(); t.goto(x1, y1); t.pendown()
    t.pencolor(color); t.pensize(size); t.goto(x2, y2)

# ৫. অক্ষ (X and Y Axis) আঁকার ফাংশন
def draw_axes():
    # X-Axis
    draw_line(-400, 0, 400, 0, "lightgray", 1)
    t.write(" X", align="left")
    # Y-Axis
    draw_line(0, -300, 0, 300, "lightgray", 1)
    t.write(" Y", align="left")

# ৬. ক্লিপিং অ্যালগরিদম
def cohen_sutherland(x1, y1, x2, y2):
    code1, code2 = get_code(x1, y1), get_code(x2, y2)
    while True:
        if not (code1 | code2): # পুরোপুরি ভেতরে
            draw_line(x1, y1, x2, y2, "blue", 4)
            break
        elif (code1 & code2): # পুরোপুরি বাইরে
            break
        else: # আংশিক ভেতরে
            code_out = code1 if code1 else code2
            if code_out & TOP:
                x = x1 + (x2 - x1) * (Y_MAX - y1) / (y2 - y1); y = Y_MAX
            elif code_out & BOTTOM:
                x = x1 + (x2 - x1) * (Y_MIN - y1) / (y2 - y1); y = Y_MIN
            elif code_out & RIGHT:
                y = y1 + (y2 - y1) * (X_MAX - x1) / (x2 - x1); x = X_MAX
            elif code_out & LEFT:
                y = y1 + (y2 - y1) * (X_MIN - x1) / (x2 - x1); x = X_MIN

            if code_out == code1:
                x1, y1, code1 = x, y, get_code(x, y)
            else:
                x2, y2, code2 = x, y, get_code(x, y)

# --- মূল প্রোগ্রাম শুরু ---
screen = turtle.Screen()
screen.tracer(0) # দ্রুত আঁকার জন্য
t = turtle.Turtle()
t.hideturtle()

# ১. অক্ষ আঁকা
draw_axes()

# ২. ক্লিপিং উইন্ডো (সবুজ বক্স)
draw_line(X_MIN, Y_MIN, X_MAX, Y_MIN, "green", 2)
draw_line(X_MAX, Y_MIN, X_MAX, Y_MAX, "green", 2)
draw_line(X_MAX, Y_MAX, X_MIN, Y_MAX, "green", 2)
draw_line(X_MIN, Y_MAX, X_MIN, Y_MIN, "green", 2)

# ৩. মূল লাইন (লাল রঙে)
x1, y1, x2, y2 = -180, -30, 300, 300
draw_line(x1, y1, x2, y2, "red", 1)

# ৪. ক্লিপ করা অংশ (নীল রঙে)
cohen_sutherland(x1, y1, x2, y2)

screen.update()
turtle.done()

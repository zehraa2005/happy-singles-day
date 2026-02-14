import turtle

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("14 Şubat Projesi")

pen = turtle.Turtle()
pen.color("red")
pen.fillcolor("red")
pen.speed(2)

def draw_heart():
    pen.begin_fill()
    pen.left(140)
    pen.forward(180)
    pen.circle(-90, 200)
    

    pen.setheading(60)
    pen.circle(-90, 200)
    pen.forward(180)
    pen.end_fill()

def write_message():
    pen.up()
    pen.setpos(0, -50)
    pen.color("white")

    message = "Happy Singles Day:/"
    pen.write(message, align="center", font=("Arial", 24, "bold"))
    pen.hideturtle()

draw_heart()
write_message()

turtle.done()
import turtle

screen = turtle.Screen()
screen.title("Turtle Pattern")

pen = turtle.Turtle()
pen.speed(0)

colors = ["red", "blue", "green", "purple", "orange"]

for i in range(36):
    pen.color(colors[i % 5])
    pen.forward(100)
    pen.right(170)

pen.hideturtle()
screen.mainloop()

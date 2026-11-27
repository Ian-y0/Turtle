import turtle

colors = ['red', 'yellow', 'green', 'purple', 'blue', 'orange']
N = 200

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)

def draw():
    for x in range(N):
        t.pencolor(colors[x % 6])
        t.width(x / 100 + 3)
        t.forward(x)
        t.left(59)

def erase():
    for x in reversed(range(N)):
        t.right(59)
        t.pencolor("black")
        t.width(x / 100 + 5)   # slightly thicker so no colour peeks out
        t.backward(x)


for i in range(60):
    draw()
    erase()
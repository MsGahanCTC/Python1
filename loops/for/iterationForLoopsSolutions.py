# 06 Solution: Turtle fun
# Each task is in its own block. Comment out (Alt+3) the ones you
# don't want to see, or run them as they are, one after another.
import turtle
 
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
 
# Task 1: 89 twists the other way, 120 gives a triangle spiral,
#         144 gives a star spiral, 121 a twisting triangle.
 
# Task 2: Rainbow hexagon
t.penup()
t.goto(-50, 280)
t.pendown()
colours = ["red", "orange", "yellow", "green", "blue", "purple"]
for c in colours:
    t.color(c)
    t.forward(100)
    t.right(60)
 
# Task 3: Flower
t.penup()
t.goto(-150, 0)
t.pendown()
t.color("hotpink")
for i in range(36):
    t.circle(80)
    t.right(10)
 
# Task 4: Filled star
t.penup()
t.goto(100, 50)
t.pendown()
t.color("gold")
t.begin_fill()
for i in range(5):
    t.forward(150)
    t.right(144)
t.end_fill()
 
turtle.done()
 

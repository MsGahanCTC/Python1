# 06 Turtle fun with for loops
# Uncomment ONE block at a time with Alt+3 / Alt+4 in Thonny,
# or just add your code under each task.
import turtle
 
screen = turtle.Screen()
screen.bgcolor("black")
t = turtle.Turtle()
t.speed(0)
t.pensize(2)
 
# EXAMPLE 1: using the loop variable. Watch the lines grow!
for i in range(60):
    t.color("gold")
    t.forward(i * 5)
    t.right(91)
 
# TASK 1: Change 91 to 89, 120, 144 and 121. What happens?
 
# TASK 2: Rainbow. Loop through a list of colours.
# colours = ["red", "orange", "yellow", "green", "blue", "purple"]
# for c in colours:
#     t.color(c)
#     t.forward(100)
#     t.right(60)
 
# TASK 3: Flower. 36 circles, turning 10 degrees each time.
# for i in range(36):
#     t.circle(100)
#     t.right(10)
 
# TASK 4: Star. A 5 point star turns 144 degrees.
# Fill it in: t.begin_fill() before the loop, t.end_fill() after.
 
turtle.done()
 

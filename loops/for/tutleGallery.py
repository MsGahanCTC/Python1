# 07 Turtle gallery challenge
# Make your own piece of turtle art using for loops.
# Your art must use:
#   [ ] at least one for loop with range()
#   [ ] the loop variable to change something (length, size or angle)
#   [ ] a list of colours
# Bonus:
#   [ ] an if/else inside the loop (e.g. even and odd sides)
#   [ ] ask the user a question with input() that changes the art
#   [ ] t.write() your name in the corner
#
# Handy commands:
#   t.color("red")   t.pensize(3)   t.circle(50)   t.dot(20)
#   t.penup()  t.pendown()  t.goto(x, y)  t.hideturtle()
#   t.begin_fill()  t.end_fill()   screen.bgcolor("black")
#   colours[i % len(colours)] picks colours in turn from a list
import turtle
 
screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)
 
# your art here
 
turtle.done()
 

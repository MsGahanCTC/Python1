# Teacher solutions: While loops lesson
# Each solution is a function so you can run one at a time from the shell,
# e.g. task2_any_shape()
import turtle
 
 
# 02 fix: accept Yes / YES / yes
def first_while_fixed():
    again = "yes"
    while again.lower() == "yes":
        print("Hello!")
        again = input("Go again? ")
    print("Bye!")
 
 
# 03 Task 2: print the counter on each line
def counting_with_number():
    counter = 1
    while counter <= 10:
        print(counter, "Hello World")
        counter = counter + 1
    print("Goodbye")
 
 
# 03 Task 3: count down from 10 to 1
def countdown():
    counter = 10
    while counter >= 1:
        print(counter)
        counter = counter - 1
 
 
# 05 Task 1: triangle
def task1_triangle():
    t = turtle.Turtle()
    sides = 0
    while sides < 3:
        t.forward(150)
        t.left(120)
        sides = sides + 1
    turtle.done()
 
 
# 05 Task 2: any regular shape
def task2_any_shape():
    t = turtle.Turtle()
    num_sides = int(input("How many sides? "))
    angle = 360 / num_sides
    side = 0
    while side < num_sides:
        t.forward(80)
        t.left(angle)
        side = side + 1
    turtle.done()
 
 
# 05 Task 3: square spiral
def task3_spiral():
    t = turtle.Turtle()
    t.speed(0)
    length = 10
    while length <= 300:
        t.forward(length)
        t.left(90)
        length = length + 10
    turtle.done()
 
 
# 05 Task 4: coloured sides
def task4_coloured():
    t = turtle.Turtle()
    num_sides = int(input("How many sides? "))
    angle = 360 / num_sides
    side = 0
    while side < num_sides:
        if side % 2 == 0:
            t.color("red")
        else:
            t.color("blue")
        t.forward(80)
        t.left(angle)
        side = side + 1
    turtle.done()
 
 
# 06 Task: pen up / pen down added
def controller_with_pen():
    t = turtle.Turtle()
    drawing = True
    while drawing:
        move = input("f, l, r, u, d or q: ")
        if move == "f":
            t.forward(50)
        if move == "l":
            t.left(90)
        if move == "r":
            t.right(90)
        if move == "u":
            t.penup()
        if move == "d":
            t.pendown()
        if move == "q":
            drawing = False
    print("Finished drawing")
    turtle.done()
 
 
# 07 Extension: digits only AND 120 or under
def validation_extension():
    age = input("Enter your age: ")
    # "or" short-circuits: int(age) only runs if age.isdigit() is True
    while not age.isdigit() or int(age) > 120:
        print("Please enter a whole number from 0 to 120")
        age = input("Enter your age: ")
    age = int(age)
    print("Next year you will be", age + 1)
 
 
# 08 Challenge: guessing game with all level ups
def guessing_game():
    secret = 7
    guesses = 0
    max_guesses = 3
    correct = False
 
    while not correct and guesses < max_guesses:
        guess = input("Guess a number from 1 to 10: ")
        while not guess.isdigit():
            guess = input("Numbers only. Guess from 1 to 10: ")
        guess = int(guess)
        guesses = guesses + 1
 
        if guess == secret:
            correct = True
        else:
            if guess < secret:
                print("Higher")
            else:
                print("Lower")
 
    if correct:
        print("Correct! You took", guesses, "guesses")
        t = turtle.Turtle()
        t.hideturtle()
        t.write("Correct!", font=("Arial", 32, "bold"))
        turtle.done()
    else:
        print("Out of guesses. It was", secret)
 

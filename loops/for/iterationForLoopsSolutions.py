# Teacher solutions: For loops lesson
# Each solution is a function so you can run one at a time from the shell,
# e.g. flower()
import turtle
 
 
# 01 Loop C fixed: missing colon, and count never changes (infinite loop)
def recap_fixed():
    count = 5
    while count > 0:
        print(count)
        count = count - 1
    print("Go!")
# Loop A prints 1 2 3. Loop B prints 10 7 4 1.
 
 
# 02 Predictions: P1 Hello World 0..4, P2 2 3 4 5, P3 2 4 6 8,
#    P4 10 down to 1 then Lift off!
#    range(0) runs zero times: the loop body never happens.
def range_modify():
    for counter in range(10):          # a
        print("Hello World", counter)
    for y in range(1, 10, 2):          # b
        print(y)
    for y in range(20, 0, -5):         # c
        print(y)
 
 
def seven_times_tables():              # d
    for n in range(1, 11):
        print("7 x", n, "=", 7 * n)
 
 
def stars():                           # e
    how_many = int(input("How many stars? "))
    for i in range(how_many):
        print("*")
 
 
# 03 Strings and lists
def friends():
    names = ["Aoife", "Cian", "Saoirse", "Oisín"]
    for name in names:
        print("Hello", name)
 
 
def name_letters():
    name = input("What is your name? ")
    for letter in name:
        print(letter.upper())
 
 
def count_vowels():
    word = input("Type a word: ")
    vowels = 0
    for letter in word:
        if letter.lower() in "aeiou":
            vowels = vowels + 1
    print("Vowels:", vowels)
 
 
# 04 while to for
def while_to_for():
    for i in range(4):                 # A
        print("Hip hip hooray!")
    for n in range(1, 11):             # B
        print(n)
    for k in range(100, 0, -25):       # C
        print(k)
# D: No. We don't know in advance how many tries the user needs,
#    so it must stay a while loop. Use for when you know how many
#    times (or have a list to go through); use while when you don't.
 
 
# 06 Turtle fun
def setup():
    screen = turtle.Screen()
    screen.bgcolor("black")
    t = turtle.Turtle()
    t.speed(0)
    t.pensize(2)
    return t
 
 
def rainbow():                         # Task 2
    t = setup()
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    for c in colours:
        t.color(c)
        t.forward(100)
        t.right(60)
    turtle.done()
 
 
def flower():                          # Task 3
    t = setup()
    t.color("hotpink")
    for i in range(36):
        t.circle(100)
        t.right(10)
    turtle.done()
 
 
def star():                            # Task 4
    t = setup()
    t.color("gold")
    t.begin_fill()
    for i in range(5):
        t.forward(200)
        t.right(144)
    t.end_fill()
    turtle.done()
 
 
# 07 Gallery: one example that ticks every box
def gallery_example():
    t = setup()
    colours = ["red", "orange", "yellow", "green", "blue", "purple"]
    size = int(input("How big (1 to 5)? "))
    for i in range(100):
        t.color(colours[i % len(colours)])
        if i % 2 == 0:
            t.pensize(3)
        else:
            t.pensize(1)
        t.forward(i * size)
        t.right(59)
    t.penup()
    t.goto(150, -250)
    t.color("white")
    t.write("My turtle art", font=("Arial", 16, "bold"))
    t.hideturtle()
    turtle.done()
 

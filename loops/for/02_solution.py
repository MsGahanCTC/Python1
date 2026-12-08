# 02 Solution: For loops and range()
# Predictions: P1 Hello World 0 to Hello World 4
#              P2 2 3 4 5
#              P3 2 4 6 8
#              P4 10 down to 1, then Lift off!
# Investigate: 1. first 0, last 4  2. range stops BEFORE the stop number
#              3. the step: how much to go up (or down) each time
#              4. range(0) runs zero times, so nothing prints
 
# a. Hello World 10 times
for counter in range(10):
    print("Hello World", counter)
 
# b. odd numbers 1 to 9
for y in range(1, 10, 2):
    print(y)
 
# c. count down from 20 in 5s
for y in range(20, 0, -5):
    print(y)
 
# d. 7 times tables
for n in range(1, 11):
    print("7 x", n, "=", 7 * n)
 
# e. stars
how_many = int(input("How many stars? "))
for i in range(how_many):
    print("*")
 

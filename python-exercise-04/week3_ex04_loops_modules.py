#Question 1: Using a for loop with a list
#Create a list of fruits
# Use a for loop to print each fruit in the list

fruits = ["apple", "orange", "banana", "grape", "mango"]

for fruit in fruits:
    print(fruit)

#Question 2: Using a while loop for countdown
#Use a while loop to create a countdown from 5 to 1

number = 5

while number >= 1:
    print(number)
    number -= 1

# Question 3: Using a for loop with range()
#Use a for loop to print the first 10 square numbers

for x in range(1, 11):
    print(x * x)

#Question 4: Using the random module
#Import the random module
#Create a list of colors
#Use a for loop to select and print 3 random colors from the list

import random

colors = ["blue", "pink", "black", "purple", "yellow"]

for color in range(3):
 print(random.choice(colors))

# Question 5: Creating and using a custom module

import math_operations as m

while True:
    print("-----Simple Calculator-----")
    print("1.Add")
    print("2.Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    req = (input("Enter request 1/2/3/4/5: "))

    if req == "5":
        print("Goodbye!")
        break

    if req in ["1", "2", "3", "4"]:

        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        if req == "1":
            result = m.add(a, b)
            print (f"The result is: {result}")

        elif req == "2":
            result = m.subtract(a, b)
            print(f"The result is: {result}")

        elif req == "3":
            result = m.multiply(a, b)
            print(f"The result is: {result}")

        elif req == "4":
            result = m.divide(a, b)
            print(f"The result is: {result}")

    else:
     print(f"Please input a value from the (1-5): ")
#Question 1: Basic Function Definition and Calling
#Define a function called 'greet' that prints "Hello, World!"
#Call the 'greet' function

def greet():
    print("Hello, World!")

greet()

#Question 2: Function with Parameters
#Define a function called 'personalized_greeting' that takes a name as a parameter and prints a personalized greeting
#Call the 'personalized_greeting' function with your name

def personalized_greeting(name):
    print("This is your personalized greeting, " + name,".")

personalized_greeting("Reuben")

#Question 3: Function with Return Value
#Define a function called 'square' that takes a number as a parameter and returns its square
#Call the 'square' function with the number 5 and print the result

def square(number):
    return number * number

print(square(5))

#Question 4: Function with Multiple Parameters and Return Value
#Define a function called 'rectangle_area' that takes length and width as parameters and returns the area of the rectangle
#Call the 'rectangle_area' function with length 4 and width 5, and print the result

def rectangle_area(length, width):
    return length * width

print(rectangle_area(4, 5))

#Question 5: Using a Function as an Argument
#Define a function called 'apply_operation' that takes a function and a number as parameters, and returns the result of applying the function to the number
#Define a function called 'double' that takes a number as a parameter and returns its double
#Use the 'apply_operation' function with the 'double' function and the number 7, and print the result

def apply_operation(function, number):
    return function(number)

def double(number):
    return number * 2

result = apply_operation(double, 7)

print(result)

#Use the 'apply_operation' function with the 'square' function (defined in Question 3) and the number 3, and print the result

result = apply_operation(square, 3)

print(result)
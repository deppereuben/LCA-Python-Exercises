#Question 1 : Variable Assingment and String Manipulation

name = input("What is yor name?: ")
age = input("How old are you?: ")

print(f"Hello {name}! ")
print(f"You are {age} years old.")

#Question 2 : Integer Operations

length = int(input("Enter the length of a rectangle?: "))
width = int(input("Enter the width of a rectangle?: "))
area = length * width

print(f"The area = {area}.")

#Question 3 : Working with Floats

celsius = float(input("Enter the temperature in Celsius: "))
Fahrenheit = (celsius * 9/5) + 32

print(f"The temperature is: {round(Fahrenheit, 2)}F")
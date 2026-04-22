#Question 1: Arithmetic and Assignment Operators

x = 5
y = 2
x += 3
y *= 2

result = x / y

print(f"Result = {result}")

#Question 2: Comparison and Logical Operators
#Create a condition that checks if a is greater than b

a = 7
b = 5

if a > b:
    print("a is greater than b")
else:
    print("a is less than or equal to b")

#Create a condition that checks if b is even (hint: use the modulus operator)

b = 8

if b % 2 == 0:
    print("b is an even number")
else:
    print("b is an odd number")

#Create a condition that checks if c is less than or equal to a

a = 8
c = 3

if c <= a: 
    print("c is less than or equal to a")
else:
    print("c is greater than a")

#Combine the above conditions using logical operators to create a 'final_condition'
#The 'final_condition' should be True if either:
#       - a is greater than b, or
#       - b is even and c is less than or equal to a

a = 8
b = 17
c = 1

final_condition = (a > b) or ((b % 2 ==0) and (c <= a))

print(f"Final Condition = {final_condition}")

#Question 3: Conditional Statements
#Ask the user to input a test score (0-100) and store it in a variable called 'score'
#Implement a grading system using if-elif-else statements
#       90-100: A
#       80-89: B
#       70-79: C
#       60-69: D
#       Below 60: F

#Print the grade for the given score

score = int(input("Enter a test score (0-100):"))

if score <= 59:
    print("Grade: F")
elif score <= 69:
    print("Grade: D")
elif score <= 79:
    print("Grade: C")
elif score <= 89:
    print("Grade: B")
elif score <= 100:
    print("Grade: A")
else:
    print("Invalid Score.")

#Question 4: Combining Operators and Conditionals
num1 = int(input("Enter a number: "))
num2 = int(input("Enter a second number: "))
operation = input("Enter a operation (+, -, *, /): ")

if operation == "+":
    print(f"The result is: {num1 + num2}")
elif operation == "-":
    print(f"The result is: {num1 - num2}")
elif operation == "*":
    print(f"The result is: {num1 * num2}")
elif operation == "/":
    if num2 == 0:
        print("undefined")
    else: 
        print(f"The result is: {num1 / num2}")
else:
    print("Invalid Operation")
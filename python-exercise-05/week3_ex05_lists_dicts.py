#Question 1: Creating and Modifying Lists
#Create a list of fruits
#Add a fruit to the end of the list
#Insert a fruit at the beginning of the list
#Remove a fruit from the list
#Print the modified list

fruits = ["pear", "orange", "mango"]

fruits.append("watermelon")
fruits.insert(0, "peach")
fruits.remove("orange")

print(fruits)

#Question 2: List Operations
#Create a list of numbers from 1 to 5
#Create a new list with each number squared
#Find the sum and average of the original numbers
#Print the results

numbers = [1, 2, 3, 4, 5]
squared = []

print(numbers)

for num in numbers:
    numbers_squared = (num * num)
    squared.append(numbers_squared)

print(squared)

sum_numbers = sum(numbers)
result = sum_numbers / len(numbers)

print(f"Sum = {sum_numbers}")
print(f"Average = {result}")

#Question 3: Creating and Modifying Dictionaries
#Create a dictionary of countries and their capitals
#Add a new country-capital pair
#Update the capital of an existing country
#Remove a country-capital pair
#Print the modified dictionary

country_capital = {"South Africa": "Pretoria",
                   "England": "London",
                   "France": "Paris",
                   }

country_capital["USA"] = "Washington D.C."

country_capital["South Africa"] = "Cape Town"

country_capital.pop("France")

print(country_capital)

#Question 4: Dictionary Operations
#Create a dictionary of fruit colors
#Print all the fruits (keys)
#Print all the colors (values)
#Print each fruit and its color
#Check if a fruit is in the dictionary and print its color

fruit_colors_dict = {"peach": "orange",
                     "apple": "green",
                     "grapes": "purple",
                     "banana": "yellow"}

print(fruit_colors_dict.keys())

print(fruit_colors_dict.values())

for fruit, color in fruit_colors_dict.items():
    print(f"Fruit: {fruit}, Color:{color}")

fruit = "banana"

if fruit in fruit_colors_dict:
    print(f"The color of {fruit} is {fruit_colors_dict[fruit]}.")
else:
    print("This fruit does not exist.")
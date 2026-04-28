 

# Question 1
# Create a list of fruits
fruits = ["apple", "banana", "orange"]

# Add a fruit to the end
fruits.append("grape")

# Insert a fruit at the beginning
fruits.insert(0, "mango")

# Remove a fruit
fruits.remove("banana")

# Print the modified list
print(fruits)

# Question 2 

# Create a list of numbers from 1 to 5
numbers = [1, 2, 3, 4, 5]

# Create a new list with each number squared
squared_numbers = [num ** 2 for num in numbers]

# Find the sum and average
total = sum(numbers)
average = total / len(numbers)

# Print results
print("Original:", numbers)
print("Squared:", squared_numbers)
print("Sum:", total)
print("Average:", average)

# Question 3

# Create a dictionary of countries and capitals
countries = {
    "USA": "Washington D.C.",
    "France": "Paris",
    "Japan": "Tokyo"
}

# Add a new country-capital pair
countries["South Africa"] = "Pretoria"

# Update the capital
countries["USA"] = "Washington"

# Remove a country
countries.pop("France")

# Print the modified dictionary
print(countries)

# Question 4 

# Create a dictionary of fruit colors
fruit_colors = {
    "apple": "red",
    "banana": "yellow",
    "grape": "purple"
}

# Print all fruits (keys)
print(fruit_colors.keys())

# Print all colors (values)
print(fruit_colors.values())

# Print each fruit and its color
for fruit, color in fruit_colors.items():
    print(fruit, "is", color)

# Check if a fruit exists
check_fruit = "apple"

if check_fruit in fruit_colors:
    print(check_fruit, "is", fruit_colors[check_fruit])
else:
    print(check_fruit, "not found")
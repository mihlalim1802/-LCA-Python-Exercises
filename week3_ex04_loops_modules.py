# Question 1: Using a for loop with a list

# Create a list of fruits
fruits = ["apple", "banana", "orange", "grape"]

# Use a for loop to print each fruit
for fruit in fruits:
    print(fruit)


# Question 2: Using a while loop for countdown

count = 5
while count >= 1:
    print(count)
    count -= 1



# Question 3: Using a for loop with range()

# Print the first 10 square numbers
for i in range(1, 11):
    print(i ** 2)



# Question 4: Using the random module

import random

# Create a list of colors
colors = ["red", "blue", "green", "yellow", "black", "white"]

# Select and print 3 random colors
for i in range(3):
    print(random.choice(colors))



# Question 1: Variable Assignment and String Manipulation

name = input("What is your name ? ")
age = input("How old are you ? ")
print(f" Hello {name} ,who is {age} of age . ")

# Question 2: Integer Operations

length = int(input("What is the length of a rectangle ? "))
width = int(input("What is the width of a rectangle ? "))
area = length * width 
print(f"The are of a rectangle is {area} . ")

# Question 3: Working with Floats

temp = float(input("What is the temperature in celsius ? "))
fahrenheit = (temp * 9/5) + 32
result = round(fahrenheit,2)
print(f"The result is {result}") 

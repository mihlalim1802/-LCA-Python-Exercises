# Question 1: Basic Function Definition and Calling

def greet():
 return (" Hello , World! ")

print(greet())

# Question 2: Function with Parameters


def personalized_greeting(name):
  return ("Mihlali")

print(personalized_greeting("name")) 

# Question 3: Function with Return Value

number = 5

def square(number):
  result = number * number
  return result

print(square(5))

# Question 4: Function with Multiple Parameters and Return Value

length = 4 
width = 5

def rectangle_area(length,width):
  result= length * width
  return result

print(rectangle_area(4,5))

# Question 5: Using a Function as an Argument

def apply_operation(function,num):
  return function(num)

def double(number):
  return number*2

print(apply_operation(double,7))

print(apply_operation(square,3))


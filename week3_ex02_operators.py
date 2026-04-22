# Question 1: Arithmetic and Assignment Operators

x = 750
y = 13

x += 3
y *= 2
result = x / y
print(result) 

# Question 2 : Comparison and Logical Operators

a = 15
b = 4
c = 10

cond1 = a > b            
cond2 = b % 2 == 0        
cond3 = c <= a            

final_condition = (a > b) or (b % 2 == 0 and c <= a)
print(f"Final Condition Result: {final_condition}")
  
# Question 3 : Conditional Statements
score = int(input("Enter your test score (0-100)"))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"The score is {score}, which results in a grade of: {grade}")

# Question 4

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter an operation (+, -, *, /): ")

if operation == "+":
   result = num1 + num2
elif operation == "-":
        result = num1 - num2
elif operation == "*":
        result = num1 * num2
elif operation == "/":
      
 if num2 == 0:
     result = "Error: Cannot divide by zero!"
else:
  result = num1 / num2


print(f"Result: {result}")





 
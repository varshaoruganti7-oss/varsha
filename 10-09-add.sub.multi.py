#program to perfom addition, substraction, multiplication and division

#taking input from the user
num1 = float(input("enter first number "))
num2 = float(input("enter first number "))

#performing operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

#To avoid the division by zero error
if num2 != 0:
    division = num1 / num2
else:
    division = "undefined(cannot divide by zero)"

# Display results
print(f"\nResults:")
print(f"Addition: {addition}")
print(f"subtraction: {subtraction}")
print(f"multiplicatin: {multiplication}")
print(f"division: {division}")
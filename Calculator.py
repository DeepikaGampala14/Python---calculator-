# Simple Calculator

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

print("Welcome to Calculator")
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Result of Addition:", add(num1, num2))
print("Result of Subtraction:", subtract(num1, num2))

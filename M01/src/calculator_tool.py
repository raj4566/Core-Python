# TODO: Define the add function that takes two arguments and returns their sum
def add(a,b):
    return a+b
# TODO: Define the subtract function that takes two arguments and returns their difference
def subtract(a,b):
    return a-b
# TODO: Define the multiply function that takes two arguments and returns their product
def multiply(a,b):
    return a*b
# TODO: Define the divide function that takes two arguments and returns their quotient
def divide(a,b):
    return a/b
# TODO: Prompt the user to enter the first number and store it in number1
number1 = float(input())
number2 = float(input())
# TODO: Prompt the user to enter the second number and store it in number2
print("Addition of the two numbers:",add(number1 ,number2))
print("Subtraction of the two numbers:", subtract(number1, number2))
print("Multiplication of the two numbers:",multiply(number1, number2))
print("Division of the two numbers:",divide(number1, number2))
# TODO: Call each function with number1 and number2 as arguments and print the result
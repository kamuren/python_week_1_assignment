def add(num1, num2):
    return int(num1) + int(num2)

def subtract(num1, num2):
    return int(num1) - int(num2)

def multiply(num1, num2):
    return int(num1) * int(num2)

def divide(num1, num2):
    return int(num1) / int(num2)

operators = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operation (+, -, *, /): ")

if operator in operators:
        result = operators[operator](num1, num2)
else:
        result = "Invalid operation"




print("The result is:", result)

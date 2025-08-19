num1=input("Enter first number: ")
num2=input("Enter second number: ")
operator=input("Enter operation (+, -, *, /): ")
result = 0;

if operator == "+":
    result = int(num1) + int(num2)
elif operator == "-":
    result = int(num1) - int(num2)
elif operator == "*":
    result = int(num1) * int(num2)    
elif operator == "/":
    result = int(num1) / int(num2)
else:
    result = "Invalid operation"



print("The result is:", result)

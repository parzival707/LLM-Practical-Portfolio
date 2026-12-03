def calculator(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b if b != 0 else "Cannot divide by zero"
    return "Invalid operation"


print("25 × 4 =", calculator(25, 4, "multiply"))
print("50 + 20 =", calculator(50, 20, "add"))
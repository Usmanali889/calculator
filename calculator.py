import math

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): 
    return a / b if b != 0 else "Error: Division by zero"

def run_calculator():
    # Mapping operations to functions (Dispatch Table)
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

    print("--- Python CLI Calculator ---")
    print("Available operations: + , - , * , /")
    
    try:
        num1 = float(input("Enter first number: "))
        op = input("Enter operator: ").strip()
        num2 = float(input("Enter second number: "))

        if op in operations:
            result = operations[op](num1, num2)
            print(f"Result: {result}")
        else:
            print("Invalid operator.")
            
    except ValueError:
        print("Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    run_calculator()
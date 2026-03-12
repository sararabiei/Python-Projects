#calculator
holder = 0

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    num1 = float(input("what is your first number: "))
    for key in operations:
        print(key)

    operation_symbol = input("pick an operation from the line above: ")
    num2 = float(input("what is your second number: "))

    first_search = operations[operation_symbol]
    first_answer = first_search(num1, num2)
    holder = first_answer
    print(f"{num1} {operation_symbol} {num2} = {holder}")

    repeat = input(f"type 'y' to continue calculating with {holder}, or type 'n' to restart: ")
    if repeat == 'n':
        calculator()
    while True:
        if repeat == 'y':
            operation_symbol = input("pick another operation: ")
            num3 = float(input("what is your next number: "))
            second_search = operations[operation_symbol]
            second_answer = second_search(holder, num3)
            
            print(f"{holder} {operation_symbol} {num3} = {second_answer}")
            holder = second_answer
            repeat = input(f"type 'y' to continue calculating with {holder}, or type 'n' to restart: ")
            if repeat == 'n':
                calculator()
calculator()
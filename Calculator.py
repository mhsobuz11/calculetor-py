# Calculator
def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2
operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}

def calculator():
    should_con = True
    num1 = float(input("what is your first number?: "))
    while should_con:
        for symbol in operations:
            print(symbol)
        operations_symbols = input("pick an operation: ")
        num2 = float(input("what is your second number?: "))
        answer = operations[operations_symbols](num1, num2)
        print(f"{num1}{operations_symbols}{num2}={answer}")
        choice = input(f"type 'Y' to continue with {answer} or 'N' to exit: ").lower()
        if choice == "y":
            num1 = answer
        else:
            should_con = False
            print("\n" * 30)
            calculator()
calculator()
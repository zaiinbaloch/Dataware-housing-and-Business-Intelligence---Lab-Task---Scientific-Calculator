# calculator.py
import math

memory = 0
last_result = 0

def calculate(choice, x=None, y=None):
    global memory, last_result

    if choice == "add": last_result = x + y
    elif choice == "sub": last_result = x - y
    elif choice == "mul": last_result = x * y
    elif choice == "div": last_result = x / y
    elif choice == "x2": last_result = x ** 2
    elif choice == "x3": last_result = x ** 3
    elif choice == "pow": last_result = math.pow(x, y)
    elif choice == "sqrt": last_result = math.sqrt(x)
    elif choice == "cbrt": last_result = x ** (1/3)
    elif choice == "sin": last_result = math.sin(math.radians(x))
    elif choice == "cos": last_result = math.cos(math.radians(x))
    elif choice == "tan": last_result = math.tan(math.radians(x))
    elif choice == "log": last_result = math.log10(x)
    elif choice == "ln": last_result = math.log(x)
    elif choice == "10x": last_result = 10 ** x
    elif choice == "ex": last_result = math.exp(x)
    elif choice == "fact": last_result = math.factorial(int(x))
    elif choice == "abs": last_result = abs(x)
    elif choice == "inv": last_result = 1 / x
    elif choice == "pi": last_result = math.pi
    elif choice == "e": last_result = math.e

    return last_result

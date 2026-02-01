import math
import sys

memory = 0
last_result = 0

def calculate(choice, x=None, y=None):
    global memory, last_result

    if choice == 1: last_result = x + y
    elif choice == 2: last_result = x - y
    elif choice == 3: last_result = x * y
    elif choice == 4: last_result = x / y
    elif choice == 5: last_result = x ** 2
    elif choice == 6: last_result = x ** 3
    elif choice == 7: last_result = math.pow(x, y)
    elif choice == 8: last_result = math.sqrt(x)
    elif choice == 9: last_result = x ** (1/3)
    elif choice == 10: last_result = math.sin(math.radians(x))
    elif choice == 11: last_result = math.cos(math.radians(x))
    elif choice == 12: last_result = math.tan(math.radians(x))
    elif choice == 16: last_result = math.log10(x)
    elif choice == 17: last_result = math.log(x)
    elif choice == 18: last_result = 10 ** x
    elif choice == 19: last_result = math.exp(x)
    elif choice == 20: last_result = math.factorial(int(x))
    elif choice == 21: last_result = abs(x)
    elif choice == 22: last_result = 1 / x
    elif choice == 23: last_result = math.pi
    elif choice == 24: last_result = math.e
    elif choice == 27: memory += last_result
    elif choice == 28: last_result = memory
    elif choice == 29: memory = 0

    return last_result


def interactive_mode():
    print("\n=== Scientific Calculator ===")
    print("""
1 Add     2 Sub     3 Mul     4 Div
5 x^2     6 x^3     7 x^y     8 sqrt
9 cbrt    10 sin    11 cos    12 tan
16 log    17 ln     18 10^x   19 e^x
20 fact   21 abs    22 1/x
23 pi     24 e
0 Exit
""")

    while True:
        try:
            choice = int(input("Choose operation: "))
            if choice == 0:
                break

            if choice in [1,2,3,4,7]:
                x = float(input("Enter x: "))
                y = float(input("Enter y: "))
                print("Result:", calculate(choice, x, y))

            elif choice in [5,6,8,9,10,11,12,16,17,18,19,20,21,22]:
                x = float(input("Enter x: "))
                print("Result:", calculate(choice, x))

            else:
                print("Result:", calculate(choice))

        except Exception as e:
            print("Error:", e)


def cron_mode():
    try:
        choice = int(sys.argv[1])
        x = float(sys.argv[2]) if len(sys.argv) > 2 else None
        y = float(sys.argv[3]) if len(sys.argv) > 3 else None

        result = calculate(choice, x, y)

        with open("cron_output.txt", "a") as f:
            f.write(f"Operation {choice}, x={x}, y={y}, Result={result}\n")

    except Exception as e:
        with open("cron_error.txt", "a") as f:
            f.write(str(e) + "\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cron_mode()
    else:
        interactive_mode()

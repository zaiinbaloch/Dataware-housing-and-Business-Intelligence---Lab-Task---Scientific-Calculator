import math

memory = 0
last_result = 0

def calculator():
    global memory, last_result

    print("\n=== Scientific Calculator ===")
    print("""
1  Add      2  Subtract     3  Multiply     4  Divide
5  x^2      6  x^3          7  x^y          8  sqrt(x)
9  cbrt(x)  10 sin          11 cos          12 tan
13 asin     14 acos         15 atan         16 log10    
17 ln       18 10^x         19 e^x          20 fact
21 abs(x)   22 1/x          23 pi           24 e
25 deg→rad  26 rad→deg      27 M+           28 MR
29 MC       30 Last Result  0  Exit
""")

    while True:
        choice = int(input("Choose operation: "))

        if choice == 0:
            break

        try:
            if choice in [1,2,3,4,7]:
                x = float(input("Enter x: "))
                y = float(input("Enter y: "))

                if choice == 1: last_result = x + y
                elif choice == 2: last_result = x - y
                elif choice == 3: last_result = x * y
                elif choice == 4: last_result = x / y
                elif choice == 7: last_result = math.pow(x, y)

            elif choice in [5,6,8,9,18,19,21,22]:
                x = float(input("Enter x: "))

                if choice == 5: last_result = x ** 2
                elif choice == 6: last_result = x ** 3
                elif choice == 8: last_result = math.sqrt(x)
                elif choice == 9: last_result = x ** (1/3)
                elif choice == 18: last_result = 10 ** x
                elif choice == 19: last_result = math.exp(x)
                elif choice == 21: last_result = abs(x)
                elif choice == 22: last_result = 1 / x

            elif choice in [10,11,12]:
                x = math.radians(float(input("Angle in degrees: ")))
                if choice == 10: last_result = math.sin(x)
                elif choice == 11: last_result = math.cos(x)
                elif choice == 12: last_result = math.tan(x)

            elif choice in [13,14,15]:
                x = float(input("Enter value: "))
                if choice == 13: last_result = math.degrees(math.asin(x))
                elif choice == 14: last_result = math.degrees(math.acos(x))
                elif choice == 15: last_result = math.degrees(math.atan(x))

            elif choice == 16:
                x = float(input("Enter x: "))
                last_result = math.log10(x)

            elif choice == 17:
                x = float(input("Enter x: "))
                last_result = math.log(x)

            elif choice == 20:
                x = int(input("Enter integer: "))
                last_result = math.factorial(x)

            elif choice == 23:
                last_result = math.pi

            elif choice == 24:
                last_result = math.e

            elif choice == 25:
                x = float(input("Degrees: "))
                last_result = math.radians(x)

            elif choice == 26:
                x = float(input("Radians: "))
                last_result = math.degrees(x)

            elif choice == 27:
                memory += last_result
                print("Stored in memory")

            elif choice == 28:
                last_result = memory

            elif choice == 29:
                memory = 0
                print("Memory cleared")

            elif choice == 30:
                print("Last Result:", last_result)
                continue

            print("Result:", last_result)

        except Exception as e:
            print("Error:", e)

calculator()

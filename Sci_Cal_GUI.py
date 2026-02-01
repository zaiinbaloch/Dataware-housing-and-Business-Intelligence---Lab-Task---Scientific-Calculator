import tkinter as tk
import math

memory = 0
last_result = 0

# ---------- Functions ----------
def calculate(op):
    global memory, last_result
    try:
        x = float(entry_x.get()) if entry_x.get() else 0
        y = float(entry_y.get()) if entry_y.get() else 0

        if op == "add": last_result = x + y
        elif op == "sub": last_result = x - y
        elif op == "mul": last_result = x * y
        elif op == "div": last_result = x / y
        elif op == "pow": last_result = math.pow(x, y)
        elif op == "x2": last_result = x ** 2
        elif op == "x3": last_result = x ** 3
        elif op == "sqrt": last_result = math.sqrt(x)
        elif op == "cbrt": last_result = x ** (1/3)
        elif op == "sin": last_result = math.sin(math.radians(x))
        elif op == "cos": last_result = math.cos(math.radians(x))
        elif op == "tan": last_result = math.tan(math.radians(x))
        elif op == "asin": last_result = math.degrees(math.asin(x))
        elif op == "acos": last_result = math.degrees(math.acos(x))
        elif op == "atan": last_result = math.degrees(math.atan(x))
        elif op == "log": last_result = math.log10(x)
        elif op == "ln": last_result = math.log(x)
        elif op == "10x": last_result = 10 ** x
        elif op == "ex": last_result = math.exp(x)
        elif op == "fact": last_result = math.factorial(int(x))
        elif op == "abs": last_result = abs(x)
        elif op == "inv": last_result = 1 / x
        elif op == "pi": last_result = math.pi
        elif op == "e": last_result = math.e

        result_label.config(text=f"Result: {last_result}")

    except Exception as e:
        result_label.config(text=f"Error: {e}")

def memory_add():
    global memory
    memory += last_result
    result_label.config(text="Stored in Memory")

def memory_recall():
    global last_result
    last_result = memory
    result_label.config(text=f"Memory: {last_result}")

def memory_clear():
    global memory
    memory = 0
    result_label.config(text="Memory Cleared")

# ---------- GUI ----------
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("420x520")
root.resizable(False, False)

tk.Label(root, text="Scientific Calculator", font=("Arial", 16, "bold")).pack(pady=10)

entry_x = tk.Entry(root, font=("Arial", 14))
entry_x.pack(pady=5)
#entry_x.insert(0,"Value 1")

entry_y = tk.Entry(root, font=("Arial", 14))
entry_y.pack(pady=5)
#entry_y.insert(0, "VAlue 2 : Optional")

result_label = tk.Label(root, text="Result:", font=("Arial", 14))
result_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

buttons = [
    ("+", "add"), ("-", "sub"), ("×", "mul"), ("÷", "div"),
    ("x²", "x2"), ("x³", "x3"), ("xʸ", "pow"), ("√", "sqrt"),
    ("∛", "cbrt"), ("sin", "sin"), ("cos", "cos"), ("tan", "tan"),
    ("asin", "asin"), ("acos", "acos"), ("atan", "atan"),
    ("log", "log"), ("ln", "ln"), ("10ˣ", "10x"), ("eˣ", "ex"),
    ("n!", "fact"), ("|x|", "abs"), ("1/x", "inv"),
    ("π", "pi"), ("e", "e")
]

r = c = 0
for text, op in buttons:
    tk.Button(frame, text=text, width=7, height=2,
              command=lambda o=op: calculate(o)).grid(row=r, column=c, padx=3, pady=3)
    c += 1
    if c == 4:
        r += 1
        c = 0

mem_frame = tk.Frame(root)
mem_frame.pack(pady=10)

tk.Button(mem_frame, text="M+", width=8, command=memory_add).grid(row=0, column=0, padx=5)
tk.Button(mem_frame, text="MR", width=8, command=memory_recall).grid(row=0, column=1, padx=5)
tk.Button(mem_frame, text="MC", width=8, command=memory_clear).grid(row=0, column=2, padx=5)

root.mainloop()

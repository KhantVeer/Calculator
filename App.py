import tkinter as tk
import math

# Create window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x550")
root.resizable(False, False)

# Entry field
expression = ""
input_text = tk.StringVar()

entry = tk.Entry(root, textvariable=input_text, font=('Arial', 20), bd=10, relief='ridge', justify='right')
entry.pack(fill='both', ipadx=8, ipady=15, padx=10, pady=10)

# Function to update expression
def press(num):
    global expression
    expression += str(num)
    input_text.set(expression)

# Clear screen
def clear():
    global expression
    expression = ""
    input_text.set("")

# Evaluate result
def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

# Scientific functions
def sin():
    global expression
    result = str(math.sin(math.radians(float(expression))))
    input_text.set(result)
    expression = result

def cos():
    global expression
    result = str(math.cos(math.radians(float(expression))))
    input_text.set(result)
    expression = result

def tan():
    global expression
    result = str(math.tan(math.radians(float(expression))))
    input_text.set(result)
    expression = result
# Feature branch update: Added new improvement
def log():
    global expression
    result = str(math.log10(float(expression)))
    input_text.set(result)
    expression = result

def ln():
    global expression
    result = str(math.log(float(expression)))
    input_text.set(result)
    expression = result

def sqrt():
    global expression
    result = str(math.sqrt(float(expression)))
    input_text.set(result)
    expression = result

def power():
    global expression
    expression += "**"
    input_text.set(expression)

# Button layout
buttons = [
    ('7','8','9','/'),
    ('4','5','6','*'),
    ('1','2','3','-'),
    ('0','.','=','+')
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    for btn in row:
        action = lambda x=btn: equal() if x == '=' else press(x)
        tk.Button(row_frame, text=btn, font=('Arial', 15), command=action)\
            .pack(side="left", expand=True, fill="both")

# Scientific buttons
sci_frame = tk.Frame(root)
sci_frame.pack(expand=True, fill="both")

tk.Button(sci_frame, text="sin", command=sin).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame, text="cos", command=cos).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame, text="tan", command=tan).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame, text="log", command=log).pack(side="left", expand=True, fill="both")

sci_frame2 = tk.Frame(root)
sci_frame2.pack(expand=True, fill="both")

tk.Button(sci_frame2, text="ln", command=ln).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame2, text="√", command=sqrt).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame2, text="x^y", command=power).pack(side="left", expand=True, fill="both")
tk.Button(sci_frame2, text="C", command=clear).pack(side="left", expand=True, fill="both")

# Run app
root.mainloop()
# Added factorial feature (closes #1)
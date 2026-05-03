import tkinter as tk

root = tk.Tk()
root.title("Calculator with History")
root.config(bg="light blue")
root.geometry("700x500+300+200")

last_operation = None

# Title
tk.Label(root, text="Simple Calculator", font=("Arial", 18), bg="light blue").grid(row=0, column=0, columnspan=4,
                                                                                   pady=10)

for c in range(4):
    root.grid_columnconfigure(c, weight=1)

# Inputs A and B
tk.Label(root, text="A:", bg="light blue").grid(row=1, column=0, sticky="e", padx=5)
entry_a = tk.Entry(root, width=12, justify="right")
entry_a.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

tk.Label(root, text="B:", bg="light blue").grid(row=1, column=2, sticky="e", padx=5)
entry_b = tk.Entry(root, width=12, justify="right")
entry_b.grid(row=1, column=3, padx=5, pady=5, sticky="ew")

# Rounding Input N
tk.Label(root, text="Round to N places:", bg="light blue").grid(row=2, column=0, columnspan=2, sticky="e", padx=5)
entry_n = tk.Entry(root, width=5, justify="center")
entry_n.grid(row=2, column=2, padx=5, pady=5, sticky="w")
entry_n.insert(0, "")  # Default rounding

# Result and Error Labels
result_label = tk.Label(root, text="Result: --", font=("Arial", 20, "bold"), bg="light blue")
result_label.grid(row=3, column=0, columnspan=4, pady=15)

error_label = tk.Label(root, text="", fg="red", bg="light blue")
error_label.grid(row=4, column=0, columnspan=4)

# History box
tk.Label(root, text="History:", bg="light blue", font=("Arial", 10, "bold")).grid(row=0, column=5)
history_box = tk.Listbox(root, width=30, height=12)
history_box.grid(row=1, column=5, rowspan=6, padx=10, pady=5, sticky="nsew")

def shake_window():
    if offsets is None:
        offsets = [10, -20, 20, -10]

    if offsets:
        curr_geo = root.geometry()
        parts = curr_geo.split('+')
        if len(parts) == 3:
            w_h, x, y = parts[0], int(parts[1]), int(parts[2])
            next_move = offsets.pop(0)
            root.geometry(f"{w_h}+{x + next_move}+{y}")
            root.after(40, lambda: shake_window(offsets))


def parse_inputs():
    try:
        a = float(entry_a.get().strip())
        b = float(entry_b.get().strip())
        return a, b
    except ValueError:
        raise ValueError("Enter valid numbers in A and B.")


def show_result(value, symbol):
    try:
        n_val = entry_n.get().strip()
        n = int(n_val) if n_val else 0
        rounded_val = round(value, n)
        display = int(rounded_val) if n <= 0 else rounded_val

        result_label.config(text=f"Result: {display}", fg="green")
        error_label.config(text="")

        history_line = f"{entry_a.get()} {symbol} {entry_b.get()} = {display}"
        history_box.insert(tk.END, history_line)
        history_box.see(tk.END)

    except ValueError:
        show_error("N must be an integer.")


def swap_inputs():
    val_a = entry_a.get()
    val_b = entry_b.get()
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    entry_a.insert(0, val_b)
    entry_b.insert(0, val_a)

def show_error(msg):
    error_label.config(text=msg)
    result_label.config(text="Result: --", fg="red")

def op_wrapper(func):
    global last_operation
    last_operation = func
    func()

def op_add():
    try:
        a, b = parse_inputs()
        show_result(a + b, "+")
    except ValueError as e:
        show_error(str(e))

def op_sub():
    try:
        a, b = parse_inputs()
        show_result(a - b, "-")
    except ValueError as e:
        show_error(str(e))

def op_mul():
    try:
        a, b = parse_inputs()
        show_result(a * b, "×")
    except ValueError as e:
        show_error(str(e))

def op_div():
    try:
        a, b = parse_inputs()
        if b == 0: raise ValueError("Cannot divide by zero.")
        show_result(a / b, "÷")
    except ValueError as e:
        show_error(str(e))

def op_per():
    try:
        a, b = parse_inputs()
        show_result(a * b / 100, "%")
    except ValueError as e:
        show_error(str(e))

def clear_all():
    global last_operation
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    result_label.config(text="Result: --", fg="black")
    error_label.config(text="")
    last_operation = None

# Enter Key Binding
root.bind("+", lambda e: op_wrapper(op_add))
root.bind("-", lambda e: op_wrapper(op_sub))
root.bind("*", lambda e: op_wrapper(op_mul))
root.bind("/", lambda e: op_wrapper(op_div))
root.bind("%", lambda e: op_wrapper(op_per))
root.bind("<Return>", lambda e: last_operation() if last_operation else op_add())

# Math Buttons
tk.Button(root, text="+", width=6, command=lambda: op_wrapper(op_add)).grid(row=5, column=0, pady=5)
tk.Button(root, text="-", width=6, command=lambda: op_wrapper(op_sub)).grid(row=5, column=1, pady=5)
tk.Button(root, text="×", width=6, command=lambda: op_wrapper(op_mul)).grid(row=5, column=2, pady=5)
tk.Button(root, text="÷", width=6, command=lambda: op_wrapper(op_div)).grid(row=5, column=3, pady=5)
tk.Button(root, text="%", width=6, command=lambda: op_wrapper(op_per)).grid(row=5, column=4, pady=5)

# Utility Buttons
tk.Button(root, text="Swap A ⇄ B", width=14, command=swap_inputs).grid(row=6, column=0, columnspan=2, pady=10)
tk.Button(root, text="Clear All", width=14, command=clear_all).grid(row=6, column=2, columnspan=2, pady=10)

tk.Button(root, text="Quit", width=10, command=root.destroy, fg="dark red").grid(row=7, column=0, columnspan=4, pady=5)
tk.Button(root, text="Clear History", command=lambda: history_box.delete(0, tk.END)).grid(row=7, column=5, pady=5)

root.mainloop()

import tkinter as tk
import math

root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x500")
root.configure(bg="#202020")

button_values = [
    ["AC", "^", "%", "/"],
    ["7", "8", "9", "x"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "root", "="]
]

ryt_symb = ["/", "x", "-", "+", "="]
top_symb = ["AC", "^", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

# Display
display = tk.Entry(
    root,
    font=("Arial", 25),
    bg="#303030",
    fg="white",
    justify="right",
    relief="flat"
)

display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=10,
    pady=15,
    sticky="nsew"
)


# Calculation function
def calculate(expression):

    expression=expression.replace("x","*")
    expression=expression.replace("^","**")

    result=eval(expression)

    return result


# Button click function
def button_clicked(value):

    if value == "AC":
        display.delete(0, tk.END)

    elif value == "root":
        try:
            number = float(display.get())
            result = math.sqrt(number)

            display.delete(0, tk.END)
            display.insert(tk.END, result)

        except ValueError:
            display.delete(0, tk.END)
            display.insert(tk.END, "Invalid number")

    elif value == "=":
        try:
            expression = display.get()
            result = calculate(expression)

            display.delete(0, tk.END)
            display.insert(tk.END, result)

        except ZeroDivisionError:
            display.delete(0, tk.END)
            display.insert(tk.END, "Cannot divide by zero")

        except (ValueError, IndexError):
            display.delete(0, tk.END)
            display.insert(tk.END, "Invalid expression")

    else:
        display.insert(tk.END, value)


# Create buttons
for row in range(row_count):

    for column in range(column_count):

        button_text = button_values[row][column]

        if button_text in ryt_symb:
            color = "#E58B32"

        elif button_text in top_symb:
            color = "#777777"

        else:
            color = "#353535"

        button = tk.Button(
            root,
            text=button_text,
            font=("Arial", 16),
            bg=color,
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            relief="flat",
            command=lambda value=button_text: button_clicked(value)
        )

        button.grid(
            row=row + 1,
            column=column,
            padx=5,
            pady=5,
            sticky="nsew"
        )


# Expand columns
for i in range(4):
    root.columnconfigure(i, weight=1)


# Expand rows
for i in range(1, 6):
    root.rowconfigure(i, weight=1)


# Run calculator
root.mainloop()

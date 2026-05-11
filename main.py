from tkinter import *

# Create window
root = Tk()
root.title("Calculator")
root.geometry("300x400")

# Entry field
entry = Entry(root, width=20, font=("Arial", 20), borderwidth=5, relief=RIDGE, justify=RIGHT)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Function to click buttons
def button_click(number):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(END, current + str(number))

# Function to clear
def button_clear():
    entry.delete(0, END)

# Function to calculate
def button_equal():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, END)
        entry.insert(END, result)
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Create buttons
for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, width=5, height=2,
               font=("Arial", 16),
               command=button_equal).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(root, text=text, width=5, height=2,
               font=("Arial", 16),
               command=lambda t=text: button_click(t)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
Button(root, text="C", width=22, height=2,
       font=("Arial", 16),
       command=button_clear, bg="red", fg="white").grid(row=5, column=0, columnspan=4, pady=10)

# Run app
root.mainloop()
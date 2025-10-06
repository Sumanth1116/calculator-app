from tkinter import *

# Create main window
root = Tk()
root.title("Calculator")
root.geometry("350x500")
root.resizable(False, False)

# Entry box to display expressions
expression = ""
input_text = StringVar()

def press(num):
    global expression
    expression += str(num)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

# Input field
entry_frame = Frame(root)
entry_frame.pack()

entry = Entry(entry_frame, font=('Arial', 24), textvariable=input_text, width=15, bd=10, insertwidth=4,
              bg="lightgray", justify='right')
entry.grid(row=0, column=0, columnspan=4)
entry.pack(ipady=15)

# Button frame
btn_frame = Frame(root, bg="lightblue")
btn_frame.pack()

# Button layout
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        Button(btn_frame, text=text, width=10, height=3, bg="lightgreen", fg="black",
               command=equal).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(btn_frame, text=text, width=10, height=3, bg="white", fg="black",
               command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)

Button(btn_frame, text="C", width=10, height=3, bg="lightcoral", fg="white",
       command=clear).grid(row=5, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()

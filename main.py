import tkinter as tk
root = tk.Tk()
root.title("Calculator")
root.resizable(False, False)
root.grid_propagate(False)
root.geometry("138x188")
screenText = ""
screen = tk.Label(root, text=screenText)
screen.grid(row=0, column=0, columnspan=3)
def onNumberClick(x):
    global screenText
    if len(screenText) >= 12:
        return
    if screenText == "ERROR":
        screenText = ""
    screenText += x
    screen.config(text=screenText)
def onOperatorClickEqual():
    global screenText
    try:
        screenText = str(round(eval(screenText),5))
        screen.config(text=screenText)
    except:
        screenText = "ERROR"
        screen.config(text=screenText)
def onOperatorClickClear():
    global screenText
    screenText = ""
    screen.config(text=screenText)
def onOperatorClickBack():
    global screenText
    if screenText == "ERROR":
        screenText = ""
    screenText = screenText[:-1]
    screen.config(text=screenText)
def onOperatorClickExit():
    root.quit()
button1 = tk.Button(root, text="1", padx=10, command=lambda: onNumberClick("1")).grid(row=1, column=0)
button2 = tk.Button(root, text="2", padx=10, command=lambda: onNumberClick("2")).grid(row=1, column=1)
button3 = tk.Button(root, text="3", padx=10, command=lambda: onNumberClick("3")).grid(row=1, column=2)
button4 = tk.Button(root, text="4", padx=10, command=lambda: onNumberClick("4")).grid(row=2, column=0)
button5 = tk.Button(root, text="5", padx=10, command=lambda: onNumberClick("5")).grid(row=2, column=1)
button6 = tk.Button(root, text="6", padx=10, command=lambda: onNumberClick("6")).grid(row=2, column=2)
button7 = tk.Button(root, text="7", padx=10, command=lambda: onNumberClick("7")).grid(row=3, column=0)
button8 = tk.Button(root, text="8", padx=10, command=lambda: onNumberClick("8")).grid(row=3, column=1)
button9 = tk.Button(root, text="9", padx=10, command=lambda: onNumberClick("9")).grid(row=3, column=2)
buttonDot = tk.Button(root, text=".", padx=10, command=lambda: onNumberClick(".")).grid(row=4, column=0)
button0 = tk.Button(root, text="0", padx=10, command=lambda: onNumberClick("0")).grid(row=4, column=1)
buttonPlus = tk.Button(root, text="+", padx=10, command=lambda: onNumberClick("+")).grid(row=4, column=2)
buttonMinus = tk.Button(root, text="-", padx=10, command=lambda: onNumberClick("-")).grid(row=1, column=4)
buttonMultiply = tk.Button(root, text="*", padx=10, command=lambda: onNumberClick("*")).grid(row=2, column=4)
buttonDivide = tk.Button(root, text="/", padx=10, command=lambda: onNumberClick("/")).grid(row=3, column=4)
buttonEquals = tk.Button(root, text="=", padx=10, command=lambda: onOperatorClickEqual()).grid(row=4, column=4)
buttonClear = tk.Button(root, text="Clear", padx=15, command=lambda: onOperatorClickClear()).grid(row=5, column=0, columnspan=2)
buttonBack = tk.Button(root, text="Back", padx=0, command=lambda: onOperatorClickBack()).grid(row=5, column=2)
buttonExit = tk.Button(root, text="Exit", padx=2, command=lambda: onOperatorClickExit()).grid(row=5, column=4)
root.mainloop()
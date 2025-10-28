from tkinter import * #type:ignore

root = Tk()

root.title("Calculator 0")
root.resizable(False, False)

pad_x = 30
pad_y = 30

def on_click(symbol: str) -> None:
    match symbol:
        case "=":
            value = eval(text_input.get())
            text_input.delete(0, END)
            text_input.insert(0, value)
        case "sqrt":
            value = eval(text_input.get())
            root_value = value ** 0.5

            text_input.delete(0, END)
            text_input.insert(0, root_value)
        case "perc":
            value = eval(text_input.get())
            perc_value = value / 100

            text_input.delete(0, END)
            text_input.insert(0, perc_value)
        case "clr":
            text_input.delete(0, END)
        case _:
            text_input.insert(END, symbol)
            

text_input = Entry(root, width=55, borderwidth=10)
text_input.grid(row=0, column=0, columnspan=5)

button_sqrt = Button(root, text="sq", padx=pad_x, pady=pad_y, command= lambda: on_click("sqrt"))
button_1 = Button(root, text="1", padx=pad_x, pady=pad_y, command= lambda: on_click("1"))
button_2 = Button(root, text="2", padx=pad_x, pady=pad_y, command= lambda: on_click("2"))
button_3 = Button(root, text="3", padx=pad_x, pady=pad_y, command= lambda: on_click("3"))
button_div = Button(root, text="/", padx=pad_x, pady=pad_y, command= lambda: on_click("/"))

button_perc = Button(root, text="%", padx=pad_x, pady=pad_y, command= lambda: on_click("perc"))
button_4 = Button(root, text="4", padx=pad_x, pady=pad_y, command= lambda: on_click("4"))
button_5 = Button(root, text="5", padx=pad_x, pady=pad_y, command= lambda: on_click("5"))
button_6 = Button(root, text="6", padx=pad_x, pady=pad_y, command= lambda: on_click("6"))
button_mult = Button(root, text="*", padx=pad_x, pady=pad_y, command= lambda: on_click("*"))

button_clr = Button(root, text="c", padx=pad_x, pady=pad_y, command= lambda: on_click("clr"))
button_7 = Button(root, text="7", padx=pad_x, pady=pad_y, command= lambda: on_click("7"))
button_8 = Button(root, text="8", padx=pad_x, pady=pad_y, command= lambda: on_click("8"))
button_9 = Button(root, text="9", padx=pad_x, pady=pad_y, command= lambda: on_click("9"))
button_e = Button(root, text="e", padx=pad_x, pady=pad_y, command= lambda: on_click("e"))

button_0 = Button(root, text="0", padx=pad_x, pady=pad_y, command= lambda: on_click("0"))
button_dec = Button(root, text=".", padx=pad_x, pady=pad_y, command= lambda: on_click("."))
button_add = Button(root, text="+", padx=pad_x, pady=pad_y, command= lambda: on_click("+"))
button_sub = Button(root, text="-", padx=pad_x, pady=pad_y, command= lambda: on_click("-"))
button_equals = Button(root, text="=", padx=pad_x, pady=pad_y, command= lambda: on_click("="))

button_sqrt.grid(row=1, column=0)
button_1.grid(row=1, column=1)
button_2.grid(row=1, column=2)
button_3.grid(row=1, column=3)
button_div.grid(row=1, column=4)

button_perc.grid(row=2, column=0)
button_4.grid(row=2, column=1)
button_5.grid(row=2, column=2)
button_6.grid(row=2, column=3)
button_mult.grid(row=2, column=4)

button_clr.grid(row=3, column=0)
button_7.grid(row=3, column=1)
button_8.grid(row=3, column=2)
button_9.grid(row=3, column=3)
button_e.grid(row=3, column=4)

button_0.grid(row=4, column=0)
button_dec.grid(row=4, column=1)
button_sub.grid(row=4, column=2)
button_add.grid(row=4, column=3)
button_equals.grid(row=4, column=4)

root.mainloop()
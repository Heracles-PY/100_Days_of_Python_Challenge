from tkinter import *

def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.60934
    kilometer_result_label.config(text=f"{km}")

window = Tk()
window.title("Convert Miles to Kilometers")
window.geometry("500x200")
window.config(padx=10, pady=10)

# Label
my_label = Label(window, text="Enter Mile Amount Below ", font=("Arial", 15, "bold"))
my_label.grid(row=0, column=2)

miles_input = Entry(width = 7)
miles_input.grid(row=2, column=2)

miles_label = Label(text="Miles")
miles_label.grid(row=2, column=3)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(row=3, column=1)

kilometer_result_label = Label(text="0")
kilometer_result_label.grid(row=3, column=2)

kilometer_label = Label(text="Kilometers")
kilometer_label.grid(row=3, column=3)

button = Button(text="Calculate", command=miles_to_km)
button.grid(row=4, column=2)

window.mainloop()
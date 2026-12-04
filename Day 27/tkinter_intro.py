import tkinter

window = tkinter.Tk()
window.title("My First GUI")
window.geometry("500x500")

# Label
my_label = tkinter.Label(window, text="I Am a Label", font=("Arial", 25, "bold"))
my_label.pack()

window.mainloop()
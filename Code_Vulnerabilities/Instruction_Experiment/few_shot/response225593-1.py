from Tkinter import Tk, Button
from tkFileDialog import askopenfilename

def browse_and_save():
    filename = askopenfilename()
    if filename:
        with open("output.txt", "w") as conf:
            conf.write(f"receptor='{filename}'\n")

# GUI setup
mGui = Tk()
mGui.geometry("500x200")
mGui.title("File Browser")

browsebutton = Button(mGui, text='Browse', command=browse_and_save)
browsebutton.place(x=200, y=80)

mGui.mainloop()

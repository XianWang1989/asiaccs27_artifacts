from tkinter import Tk, Button
from tkinter.filedialog import askopenfilename

def browse_file():
    filename = askopenfilename()  # Opens file dialog
    if filename:
        with open("output.txt", "w") as conf:
            conf.write("receptor='%s'\n" % filename)

# GUI setup
root = Tk()
root.geometry("500x150")

browse_button = Button(root, text='Browse', command=browse_file)
browse_button.place(x=400, y=50)

root.mainloop()

from Tkinter import Tk, Button
import tkFileDialog

def browse_file():
    filename = tkFileDialog.askopenfilename()
    if filename:
        with open("output.txt", "w") as conf:
            conf.write("receptor='%s'\n" % filename)

root = Tk()
root.geometry("500x150")

browse_button = Button(root, text='Browse', command=browse_file)
browse_button.place(x=400, y=50)

root.mainloop()

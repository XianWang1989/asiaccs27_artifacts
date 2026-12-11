import Tkinter as tk
import tkFileDialog

def browse_and_save():
    filename = tkFileDialog.askopenfilename()
    if filename:
        print("Selected file:", filename)  # Optional: print to console
        with open("output.txt", "w") as conf:
            conf.write("receptor='" + filename + "'\n")

# Create main window
mGui = tk.Tk()
mGui.geometry("500x150")
mGui.title("File Selector")

# Create the Browse button
browsebutton = tk.Button(mGui, text='Browse', command=browse_and_save)
browsebutton.place(x=400, y=50)

# Start GUI loop
mGui.mainloop()

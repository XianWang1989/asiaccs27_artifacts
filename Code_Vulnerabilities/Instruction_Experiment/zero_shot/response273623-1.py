from tkinter import *

class Q1:
    def __init__(self, master):
        self.master = master
        Label(self.master, text='What is 3 + 3?').grid()
        self.option_1 = Button(self.master, text='5', command=self.incorrect)
        self.option_1.grid()
        self.option_2 = Button(self.master, text='6', command=self.correct)
        self.option_2.grid()

    def correct(self):
        self.option_1.config(state=DISABLED)
        self.option_2.config(state=DISABLED)
        Label(self.master, text='Correct').grid()
        Button(self.master, text='Next Question', command=self.nextq).grid()

    def incorrect(self):
        self.option_1.config(state=DISABLED)
        self.option_2.config(state=DISABLED)
        Label(self.master, text='Incorrect').grid()
        Button(self.master, text='Next Question', command=self.nextq).grid()

    def nextq(self):
        self.master.destroy()  # Close current window
        new_root = Tk()        # Create new root window
        Q2(new_root)
        new_root.mainloop()

class Q2:
    def __init__(self, master):
        self.master = master
        Label(self.master, text='Question 2: What is 5 + 5?').grid()
        Button(self.master, text='10', command=self.finish).grid()
        Button(self.master, text='9', command=self.finish).grid()

    def finish(self):
        Label(self.master, text='Thanks for playing!').grid()

def main():
    root = Tk()
    Q1(root)
    root.mainloop()

if __name__ == '__main__':
    main()

from tkinter import *

root = Tk()
root.geometry("200x300")
title = root.title("main Window")

def topwin():
    top = Toplevel()
    top.geometry("200x300")
    top.title("Top Window")
    label = Label(top, text="This is a Top Level Window")
    label.pack(pady=20)
    top.mainloop()
    
l1=Label(root, text="This is a Main Window")
l1.pack(pady=20)

button1 = Button(root, text="Open Top Window", command=topwin)
button1.pack(pady=10)

root.mainloop()
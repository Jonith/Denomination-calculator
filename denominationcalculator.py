from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from Toplevelwindow import topwin

root = Tk()
root.geometry("400x400")
root.title("Denomination Calculator")
root.configure(bg="#f0f0f0")

i1=Image.open("app_img.jpg")
i1=i1.resize((100, 100))
photo=ImageTk.PhotoImage(i1)

l1=Label(root, image=photo, bg="#f0f0f0")
l1.pack(pady=20)

l2=Label(root, text="Welcome to Denomination Calculator", font=("Helvetica", 16), bg="#f0f0f0")
l2.pack(pady=10)

def msg():
    m1=messagebox.showinfo("Information", "This is a Denomination Calculator application.")
    if m1 == "ok":
        topwin()
        
b1=Button(root, text="Let's get started", command=msg, bg="#4CAF50", fg="white", font=("Helvetica", 12))
b1.pack(pady=20)

def topwin():
    top = Toplevel()
    top.geometry("400x400")
    top.title("Top Window")
    top.configure(bg="#f0f0f0")
    
    label = Label(top, text="Enter total amount:", font=("Helvetica", 14), bg="#f0f0f0")
    label.pack(pady=20)

    entry = Entry(top, font=("Helvetica", 14))
    entry.pack(pady=10)

    l1=Label(top, text="₹2000: ", font=("Helvetica", 12), bg="#f0f0f0")
    l1.pack(pady=5)
    l2=Label(top, text="₹500: ", font=("Helvetica", 12), bg="#f0f0f0")
    l2.pack(pady=5)
    l3=Label(top, text="₹100: ", font=("Helvetica", 12), bg="#f0f0f0")
    l3.pack(pady=5)

    e1=Entry(top, font=("Helvetica", 12))
    e1.pack(pady=5)
    e2=Entry(top, font=("Helvetica", 12))
    e2.pack(pady=5)
    e3=Entry(top, font=("Helvetica", 12))   
    e3.pack(pady=5)

    def calculate():
        try:
            amount = int(entry.get())
            if amount < 0:
                messagebox.showerror("Error", "Please enter a positive amount.")
                return
            
            notes_2000 = amount // 2000
            amount %= 2000
            
            notes_500 = amount // 500
            amount %= 500
            
            notes_100 = amount // 100
            amount %= 100
            
            e1.delete(0, END)
            e2.delete(0, END)
            e3.delete(0, END)
            
            e1.insert(0, str(notes_2000))
            e2.insert(0, str(notes_500))
            e3.insert(0, str(notes_100))
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid integer amount.")

    button2 = Button(top, text="Calculate", command=calculate, bg="#4CAF50", fg="white", font=("Helvetica", 12))
    button2.pack(pady=20)

    top.mainloop()

root.mainloop()
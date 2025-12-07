import os
import shutil
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

def erase(event=None):
    if e1.get() == "search":
        e1.delete(0, 'end')

def add(event=None):
    if e1.get() == '':
        e1.insert(0, "search")

def organize_files(directory):
    if not os.path.exists(directory):
        messagebox.showwarning("Error", "Please provide a valid directory")
        return
    try:
        os.chdir(directory)
        for filename in os.listdir():
            if os.path.isfile(filename):
                file_extension = filename.split('.')[-1]
                if not os.path.exists(file_extension):
                    os.makedirs(file_extension)
                shutil.move(filename, os.path.join(file_extension, filename))
        messagebox.showinfo("Success", "Files organized successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

root = Tk()

root.state('zoomed')
root.wm_title("File Organizer")
root.resizable(False, False)
root.config(bg="#0c6170")

tree_img = Image.open("1.png")
tree_img = tree_img.convert("RGBA")
tree_photo = ImageTk.PhotoImage(tree_img)

tree_label = Label(root, image=tree_photo, bg="#0c6170")
tree_label.place(x=700, y=150)

tree_img2 = Image.open("2.png")  
tree_img2 = tree_img2.convert("RGBA")  
tree_photo2 = ImageTk.PhotoImage(tree_img2)

tree_label2 = Label(root, image=tree_photo2, bg="#0c6170")  
tree_label2.place(x=1, y=290)

l2 = Label(text="Python Project", bg="#0c6170", fg="#DBF5F0", font=("consolas", 35))
l2.pack(anchor=CENTER)

l3 = Label(text="Binary Beasts", bg="#0c6170", fg="#DBF5F0", font=("consolas", 35))
l3.pack(anchor=CENTER)

t4 = '''
        The File Organizer is a Python-based utility designed to automate the organization of files in a specified directory. 
        The objective of the project of the project was to provide a simple and automated solution to help users manage their digital files more 
        efficiently by categorizing them into folders based on their file types, which saves time and enhances productivity.
'''
l4 = Label(text=t4, fg="#37beb0", bg="#0c6170", font=("Consolas", 15))
l4.pack(anchor=CENTER, pady=70)

l1 = Label(text="Enter the directory to organize: ", bg="#0c6170", fg="#37beb0", font=("Consolas", 15))
l1.pack(anchor=CENTER, pady=10)

e1 = Entry(bg="#a4e5e0", fg="green", font=("Consolas", 15), insertbackground="green")
e1.insert(0, "search")
e1.bind('<FocusIn>', erase)
e1.bind('<FocusOut>', add)
e1.pack(anchor=CENTER, pady=2)

b1 = Button(text="Organize!", bg="#37beb0", foreground="#a4e5e0", activebackground="green", 
            command=lambda: organize_files(e1.get()))
b1.pack(anchor=CENTER, pady=10)

footer = Label(text="Created by BinaryBeasts | Backend By: Shambhvi, Shivika | Frontend By: stuti, Tanishka", 
               bg="#37beb0", fg="#0c6170", font=("Consolas", 15))
footer.place(y=750, x=0, height=50, width=1750)

root.mainloop()

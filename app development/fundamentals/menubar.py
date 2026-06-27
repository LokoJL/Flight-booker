import tkinter as tk
from tkinter import Menu
window=tk.Tk()
window.title("menu bar")
window.geometry("800x1000")

def new_file():
    print("new file cretated")

def open_file():
    print("file open")

def save_file():
    print("file saved")


#create a menubar
memubar=Menu(window) 
window.config(menu=memubar)

#creating file menu

file_menu=Menu(memubar)
memubar.add_cascade(menu=file_menu,label="File")
#adding file menu options

file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="save",command=save_file)


edit_menu=Menu(memubar)
memubar.add_cascade(label="Edit",menu=edit_menu)

edit_menu.add_command(label="cut")
edit_menu.add_command(label="copy")
edit_menu.add_command(label="paste")


window.mainloop()


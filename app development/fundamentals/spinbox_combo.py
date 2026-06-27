import tkinter as tk
from tkinter import ttk
window=tk.Tk()
window.title("spinbox_combo")
window.geometry("800x1000")

def show_result():
    selected_fruit=fruit_spinbox.get()
    age=age_spinbox.get()
    print(selected_fruit)
    print(age)

def on_select(event):
    selected_item=combo_box.get()
    print(selected_item)

#spinbox with text gvaluuuuuuuuuuu

fruit_spinbox=tk.Spinbox(window,values=("apple","watermelon","babana","grape","guava"))
fruit_spinbox.pack()

age_spinbox=tk.Spinbox(window,from_=1,to=100,state="readonly",increment=0.5)
age_spinbox.pack()

combo_box=ttk.Combobox(window,values=("chicken","beef","lamb","pork","vegan"),state="readonly")
combo_box.pack()

#binding select event to combobox
combo_box.bind("<<ComboboxSelected>>",on_select)


submit_buttton=tk.Button(window,text="Submit results.",command=show_result)
submit_buttton.pack()


window.mainloop()
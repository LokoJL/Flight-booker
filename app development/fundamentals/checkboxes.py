import tkinter as tk
from tkinter import ttk

window=tk.Tk()
window.title("Chocalate")
window.geometry("800x600")
def show_details():
    selected_color=colorvar.get()
    print(selected_color)
    if hobby1_var.get():
        print("se;ected hobby 1")
    if hobby3_var.get():
        print("se;ected hobby 2")
    if hobby2_var.get():
        print("se;ected hobby 1")

#creating stringvar objects
colorvar=tk.StringVar(value="red")
hobby1_var=tk.BooleanVar(value=True)
hobby2_var=tk.BooleanVar(value=False)
hobby3_var=tk.BooleanVar(value=False)
#
choose_color_label=tk.Label(window,text="choose a color",font=("Helvetica",50),bg="beige")
choose_color_label.place(x=40,y=30)


#radiobuttons

red_button=ttk.Radiobutton(window,text="Green",value="blue",variable=colorvar)
red_button.place(x=40,y=120)

green_button=ttk.Radiobutton(window,text="Blue",value="red",variable=colorvar)
green_button.place(x=40,y=180)

blue_button=ttk.Radiobutton(window,text="Red",value="green",variable=colorvar)
blue_button.place(x=40,y=240)

#checkbuttons
hobby1=ttk.Checkbutton(window,text="hobby1",variable=hobby2_var)
hobby1.pack()
hobby2=ttk.Checkbutton(window,text="hobby2",variable=hobby3_var)
hobby2.pack()
hobby3=ttk.Checkbutton(window,text="hobby3",variable=hobby1_var)
hobby3.pack()


submit_button=tk.Button(window,text="Submit",font=("Helvetica",50),foreground="red",command=show_details)
submit_button.place(x=400,y=300)


window.mainloop()
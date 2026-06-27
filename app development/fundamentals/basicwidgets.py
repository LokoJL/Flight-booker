import tkinter as tk

window=tk.Tk()
window.title('label,entry,button')
window.geometry("1000x800")
window.config(bg="beige")

name_label=tk.Label(window,
                    text="Enter your name",
                    font=("Georgia",78),
                    fg="indigo",
                    bg="red",
                    width=13,
                    height=5,
                    bd=10,
                    relief=tk.GROOVE)

name_label.pack()

name_entry=tk.Entry(window,font=("Times New Roman",40),fg="red",bg="indigo",width=40)
name_entry.pack()

name_button=tk.Button(window,
                      text="click for free burger",
                      font=("Georgia",67),
                      fg="blue",
                      bg="yellow",
                      state=tk.ACTIVE,
                      command=window.destroy) # to enable whether it is clickable ACTIVE=clickable, DISABLE=not NORMAL=default
name_button.pack()



window.mainloop()
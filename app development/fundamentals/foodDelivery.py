import tkinter as tk
window=tk.Tk()
window.title("Food delivery app.")
window.geometry("800x1000")
window.config(bg="red")

email_label=tk.Label(window,text="Enter your email:",width=17,font=("Times New Roman",25),bg="red")
email_label.place(x=16,y=50)

email_entry=tk.Entry(window,font=("Times New Roman",25),width=20,bg="red")
email_entry.place(x=220,y=50)

password_label=tk.Label(window,text="Enter your password:",width=17,font=("Times New Roman",25),bg="red")
password_label.place(x=35,y=100)

password_entry=tk.Entry(window,font=("Times New Roman",25),width=20,bg="red",show="*")
password_entry.place(x=258,y=100)

window.mainloop()

import tkinter as tk

window=tk.Tk()
window.title("geometry mango-place, pack, grid")
window.geometry("700x700")
window.config(bg="grey")
#place

"""email_label=tk.Label(window,text="Enter your email.",font=("Times New Roman",30),fg="black",bg=("grey"))
email_label.place(x=30,y=30)

email_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey")
email_entry.place(x=400,y=30)

password_label=tk.Label(window,text="Enter your password.",font=("Times New Roman",30),bg="grey")
password_label.place(x=30,y=100)

password_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey",show="*")
password_entry.place(x=400,y=100)

finish_button=tk.Button(window,font=("Georgia",45),text="Continue.",fg="black",bg="grey",state=tk.ACTIVE)
finish_button.place(x=30,y=400)

exit_button=tk.Button(window,font=("Georgia",45),text="EXIT",fg="black",bg="grey",state=tk.ACTIVE,command=window.destroy)
exit_button.place(x=500,y=400)"""

#grid mango

email_label=tk.Label(window,text="Enter your email.",font=("Times New Roman",30),fg="black",bg=("grey"))


email_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey")


password_label=tk.Label(window,text="Enter your password.",font=("Times New Roman",30),bg="grey")


password_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey",show="*")


finish_button=tk.Button(window,font=("Georgia",45),text="Continue.",fg="black",bg="grey",state=tk.ACTIVE)


exit_button=tk.Button(window,font=("Georgia",45),text="EXIT",fg="black",bg="grey",state=tk.ACTIVE,command=window.destroy)



window.mainloop()
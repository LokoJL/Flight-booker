import tkinter as tk

window=tk.Tk()
window.title("Login")
window.geometry("700x700")
window.config(bg="grey")

email_label=tk.Label(window,text="Enter your email.",font=("Times New Roman",30),fg="black",bg=("grey"))
email_label.pack(pady=10)

email_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey")
email_entry.pack(pady=10)

password_label=tk.Label(window,text="Enter your password.",font=("Times New Roman",30),bg="grey")
password_label.pack(pady=10)

password_entry=tk.Entry(window,font=("Times New Roman",20),bg="grey",show="*")
password_entry.pack(pady=10)

finish_button=tk.Button(window,font=("Georgia",45),text="Continue.",fg="black",bg="grey",state=tk.ACTIVE)
finish_button.pack(pady=20)

exit_button=tk.Button(window,font=("Georgia",45),text="EXIT",fg="black",bg="grey",state=tk.ACTIVE,command=window.destroy)
exit_button.pack(pady=50)
window.mainloop()


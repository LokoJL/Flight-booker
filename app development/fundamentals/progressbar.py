import tkinter as tk
from tkinter import ttk
window=tk.Tk()
window.title("progress bar")
window.geometry("800x1000")

def start_progress():
    progress_bar3.start()

def stop_progress():
    progress_bar3.stop()


progress_bar1=ttk.Progressbar(window,length=150)
progress_bar1["value"]=50
progress_bar1.pack(pady=100)

progress_bar3=ttk.Progressbar(window,orient="vertical",length=150,mode="indeterminate")
progress_bar3.pack(pady=200)

start_button=tk.Button(window,text="start",bg="red",command=start_progress)
start_button.pack()

stop_button=tk.Button(window,text="stop",bg="red",command=stop_progress)
stop_button.pack()

window.mainloop()
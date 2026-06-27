import tkinter as tk
import calendar
window=tk.Tk()
window.title("Calendar")
window.geometry("500x500")

def open_calendar():
    try:
        year=int(year_entry.get())
        calendar_content=calendar.calendar(year)
        cal_window=tk.Toplevel(window)
        cal_window.title("Year:"+str(year))
        cal_window.geometry("880x800")
        text_area=tk.Text(cal_window,wrap="none",font=("Courier",20))
        text_area.insert(tk.END,calendar_content)
        text_area.pack(expand=True,fill="both")
        

    except ValueError:

        print("Input a number")
        
        

title_label=tk.Label(window,text="CALENDAR",bg="beige",font=("Times New Roman",70))
title_label.pack()

enteryear_label=tk.Label(window,text="Enter the year",bg="yellow",font=("Times New Roman",30))
enteryear_label.pack(pady=10)

year_entry=tk.Entry(window,bg="beige",font=("Times New Roman",30),width=10)
year_entry.pack(pady=10) 

submit_button=tk.Button(window,text="Submit",font=("Times New Roman",40),bg="yellow",command=open_calendar)
submit_button.pack(pady=10)

exit_button=tk.Button(window,text="Exit",bg="beige",font=("Times New Roman",30),command=window.destroy)
exit_button.pack()

window.mainloop()
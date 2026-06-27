import tkinter as tk
from tkinter import ttk

window=tk.Tk()
window.geometry("700x600")
window.title("Flight Booker")
window.config(bg="beige")

def total_price():
    selected_flight=destination_combo.get()
    selected_class=class_variable.get()
    if selected_flight=="New York":
        Base=700
        Addition=0
        if selected_class=="Business":
            Addition=200
        if selected_class=="First_class":
            Addition=500
    if selected_flight=="Paris":
        Base=500
        Addition=0
        if selected_class=="Business":
            Addition=200
        if selected_class=="First_class":
            Addition=500

    if selected_flight=="Tokyo":
        Base=900
        Addition=0
        if selected_class=="Business":
            Addition=200
        if selected_class=="First_class":
            Addition=500
    
    calculated_price=Base+Addition
    Total_price_label.config(text="Total Price:"+str(calculated_price))


select_label=tk.Label(window,text="Select destination:",font=("Times New Roman",30))
select_label.pack()

destination_combo=ttk.Combobox(window,values=["New York","Paris","Tokyo"])
destination_combo.place(x=245,y=75)

class_label=tk.Label(window,text="Select Class:",font=("Times New Roman",30))
class_label.place(x=260,y=150)

class_variable=tk.StringVar(value="Economy")



economy_button=ttk.Radiobutton(window,text="Economy",value="Economy",variable=class_variable)
economy_button.place(x=150,y=250)
business_button=ttk.Radiobutton(window,text="Business (+$200)",value="Business",variable=class_variable)
business_button.place(x=270,y=250)
firstclass_button=ttk.Radiobutton(window,text="First Class (+$500)",value="First_class",variable=class_variable)
firstclass_button.place(x=420,y=250)

calculate_button=tk.Button(window,text="Calculate Price",font=("Times New Roman",30),command=total_price)
calculate_button.place(x=230,y=310)

Total_price_label=tk.Label(window,text="",font=("Times New Roman",30))
Total_price_label.place(x=245,y=400)



window.mainloop()
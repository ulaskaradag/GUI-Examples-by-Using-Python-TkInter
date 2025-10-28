import tkinter as tk
from tkinter import ttk


def calculate():
    bill = float(bill_entry.get())
    percentage = 0
    if ser_combo.get() == "Poor (5%)":
        percentage = 5
    elif ser_combo.get() == "OK (10%)":
        percentage = 10
    elif ser_combo.get() == "Good (12.5%)":
        percentage = 12.5
    elif ser_combo.get() == "Great (15%)":
        percentage = 15
    else:
        percentage = 20
    tip = bill * percentage / 100
    total = bill + tip
    if selected_radio_item.get() == "tip":
        tip_label.config(text="Tip: " + str(round(tip , 2)))
    elif selected_radio_item.get() == "total":
        total_label.config(text="Total: " + str(round(total , 2)))
    else:
        tip_label.config(text="Tip: " + str(tip))
        total_label.config(text="Total: " + str(total))

def clear():
    tip_label.config(text="Tip: ")
    total_label.config(text="Bill: ")
    bill_entry.delete(0 , tk.END)

win = tk.Tk()
win.title("Tip Calculator")
win.geometry("1000x300")

win.columnconfigure(0 , weight=1)
win.columnconfigure(1 , weight=2)

win.rowconfigure(0 , weight=1)
win.rowconfigure(1 , weight=0)

#First frame on the left column
inputs = ttk.Labelframe(win ,text="Inputs")
inputs.grid(row=0, column=0 , sticky="nswe", padx=5, pady=5)

inputs.columnconfigure(0, weight=1)
inputs.rowconfigure(0, weight=1)

bill_label = tk.Label(inputs , text="Bill: " , anchor="w")
bill_label.grid(row=0, column=0, sticky="nswe", padx=5, pady=5)

bill = tk.StringVar(value="")
bill_entry = tk.Entry(inputs , width=10)
bill_entry.grid(row=0 , column=1 , sticky="nswe" , padx=5, pady=5)

ser_label = tk.Label(inputs , text="Service: " , anchor="w")
ser_label.grid(row=2,column=0 , sticky="nswe", padx=5 , pady=5)

selected_combo_item = tk.StringVar(value="Good (12.5%)")
ser_combo = ttk.Combobox(inputs, width=20, textvariable=selected_combo_item,
                      values=["Poor (5%)", 
                              "OK (10%)", 
                              "Good (12.5%)", 
                              "Great (15%)",
                              "Excellent (20%)"],
                              state="readonly")

ser_combo.grid(row=2 , column=1 , sticky="nswe" , padx=5 , pady=5)

round_label = tk.Label(inputs , text="Rounding: " , anchor="w")
round_label.grid(row=3, column=0, sticky="nswe" , padx=5 , pady=5)

selected_radio_item = tk.StringVar(value="none")
radio1 = ttk.Radiobutton(inputs , text="No rounding" , value="none" ,variable=selected_radio_item)
radio1.grid(row=3 , column=1 , sticky="nswe" , padx=5 , pady=5)

radio2 = ttk.Radiobutton(inputs , text="Round tip" ,value="tip", variable=selected_radio_item)
radio2.grid(row=4 , column=1 , sticky="nswe" , padx=5 , pady=5)

radio3 = ttk.Radiobutton(inputs , text="Round total" ,value="total", variable=selected_radio_item)
radio3.grid(row=5 , column=1 , sticky="nswe" , padx=5 , pady=5)

#Second frame on the right column
result = ttk.Labelframe(win , text="Result")
result.grid(row=0 , column=1, sticky="nswe" , padx=5 , pady=5)

result.columnconfigure(0, weight=1)
result.rowconfigure(0 , weight=1)

tip_label = tk.Label(result , text="Tip: " , anchor="w")
tip_label.grid(row=0 , column=0 , sticky="nswe" , padx=5 , pady=5)

total_label = tk.Label(result , text="Total: " , anchor="w")
total_label.grid(row=1,column=0 , sticky="nswe" , padx=5 , pady=5)

#Button frame on bottom row
button_frame = ttk.Frame(win)
button_frame.grid(row=1, column=0,sticky="sw", pady=10)

calculate_btn = ttk.Button(button_frame, text="Calculate", command=calculate)
calculate_btn.grid(row=0, column=0,sticky="w", padx=10)

clear_btn = ttk.Button(button_frame, text="Clear" , command=clear)
clear_btn.grid(row=0 , column=1 ,sticky="w", padx=10)

win.mainloop()
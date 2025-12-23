from tkinter import *
def miles_to_km():
    miles = miles_Input.get()
    km = round(float(miles)*1.60934)
    calculate_lebel.config(text=f"{km}km")

window = Tk()
window.minsize(600, 400)
window.title("Miles to Kilometer Converter")
window.config(padx=100, pady=100)

miles_Input = Entry()
miles_Input.grid(row=0, column=1)


miles_label= Label(text="Miles")
miles_label.grid(row=0, column=2)

is_equal_to = Label(text="Is equal ")
is_equal_to.grid(row=1, column=0)


calculate_lebel = Label(text = "0")
calculate_lebel.grid(row=1, column=1)

km_lebel = Label(text = "Km")
km_lebel.grid(row=1, column=2)

calculate_button = Button(text="Calculate",command=miles_to_km)
calculate_button.grid(row=2, column=1)


















window.mainloop()
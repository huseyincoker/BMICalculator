import tkinter

window = tkinter.Tk()
window.title("BMI Calculator")
window.minsize(width=300 , height=300)

#Weight
weight_label = tkinter.Label(text="Enter your weight (kg)" , pady= 20)
weight_label.pack()

weight_entry = tkinter.Entry(width=15 )
weight_entry.pack()

#Height
height_label = tkinter.Label(text="Enter your height (cm)" , pady= 20)
height_label.pack()

height_entry = tkinter.Entry(width=15 )
height_entry.pack()

#result
result_label = tkinter.Label(pady=20)
result_label.pack()


def calculate_bmi():
    try:
        kg = float(weight_entry.get())
        height = float(height_entry.get())/100

        if kg <= 0 or height <= 0:
            result_label.config(text="Please enter values greater than 0")
            return


        bmi = kg  / (height**2)
        bmi = round(bmi , 2)

        if bmi <= 18.5:
            result_label.config(text=f"Your BMI is {bmi}. Underweight")
        if bmi <= 25:
            result_label.config(text=f"Your BMI is {bmi}. Healthy weight")
        if bmi <= 30:
            result_label.config(text=f"Your BMI is {bmi}. Overweight")
        else:
            result_label.config(text=f"Your BMI is {bmi}. Obesity")

    except ValueError:
        result_label.config(text="Please enter a valid value")



bmi_button = tkinter.Button(text="Calculate",width=15, height=1 , command=calculate_bmi)
bmi_button.pack()



window.mainloop()
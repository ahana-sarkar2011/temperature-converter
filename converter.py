from tkinter import *

def convert():
    errorLab.grid_forget()
    farenheit.grid_forget()
    try:
        celciusnum = float(celcius.get())
        farenheitnum = (celciusnum*1.8)+32
        farenheit.config(text=str(farenheitnum)+"F")
        farenheit.grid(row=4,column=0,pady=20)
    except ValueError:
        print("Only numbers")
        errorLab.grid(row=5,column=0)


root = Tk()
root.geometry("500x400")
root.config(background="pink")
root.title("Temperature converter")

heading = Label(root,text="Celcius - Farenheit",font=("Arial",30),bg="red",fg="yellow")
heading.grid(row=0,column=0,padx=70,pady=20)

entercel = Label(root,text="Please enter celcius temperature:",font=("Arial",20),bg="purple",fg="white")
entercel.grid(row=1,column=0)

celcius = Entry(root,font=("Arial",20))
celcius.grid(row=2,column=0,pady=30)

convertbutton = Button(root,text="convert",font=("Arial",20),bg="blue",fg="red",command=convert)
convertbutton.grid(row=3,column=0)

farenheit= Label(root,font=("Arial",20),bg="red",fg="blue")

errorLab = Label(root,text="Only numbers",font=("Arial",20))

root.mainloop()
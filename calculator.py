from tkinter import *

root=Tk()
root.title("calculator")
root.configure(background="black")
e=Entry(root, width=40, borderwidth=5,bg="black", fg="white",font=("Arial", 14,"bold"))
e.grid(row=0, column=0, columnspan=4,padx=10, pady=10)
e.insert(0, "0")

def click(number):
    current=e.get()
    e.delete(0, END)
    e.insert(0, str(current) + str(number))

def clear():
    e.delete(0, END)

def add():
    firstnumber=e.get()
    global fnum
    global math
    math="addition"
    fnum=int(firstnumber)
    e.delete(0, END)


def equal():
    secondnumber=e.get()
    e.delete(0, END)
    if math=="addition":
        e.insert(0, fnum+int(secondnumber))
    elif math=="subtraction":
        e.insert(0, fnum-int(secondnumber))
    elif math=="multiplication":
        e.insert(0, fnum*int(secondnumber))
    elif math=="division":
        e.insert(0, fnum/int(secondnumber))

def sub():
    firstnumber=e.get()
    global fnum
    global math
    math="subtraction"
    fnum=int(firstnumber)
    e.delete(0, END)

def division():
    firstnumber=e.get()
    global fnum
    global math
    math="division"
    fnum=int(firstnumber)
    e.delete(0, END)

def mul():
    firstnumber=e.get()
    global fnum
    global math
    math="multiplication"
    fnum=int(firstnumber)
    e.delete(0, END)
    
#Button creation
button1=Button(root, text="1", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(1))
button2=Button(root, text="2", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(2))
button3=Button(root, text="3", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(3))
button4=Button(root, text="4", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(4))
button5=Button(root, text="5", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(5))
button6=Button(root, text="6", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(6))
button7=Button(root, text="7", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda:click(7))
button8=Button(root, text="8", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(8))
button9=Button(root, text="9", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(9))
button0=Button(root, text="0", font=("Arial", 14,"bold"), fg="white", bg="black", padx=50, pady=20, command=lambda: click(0))
buttonadd=Button(root, text="+", font=("Arial", 14,"bold"), fg="white", bg="orange", padx=48, pady=20, command=add)
buttonsub=Button(root, text="-", font=("Arial", 14,"bold"), fg="white", bg="orange", padx=50, pady=20, command=sub)
buttondiv=Button(root, text="/", font=("Arial", 14,"bold"), fg="white", bg="orange", padx=50, pady=20, command=division)
buttonmul=Button(root, text="*", font=("Arial", 14,"bold"), fg="white", bg="orange", padx=50, pady=20, command=mul)
buttoneq=Button(root, text="=", font=("Arial", 14,"bold"), fg="white", bg="orange", padx=48, pady=20, command=equal)
buttonclear=Button(root, text="clear", font=("Arial" ,14,"bold"), fg="white" ,bg = "red" ,padx = 30 ,pady = 20 ,command = clear)
#button alignment
button1.grid(row="3", column="0")
button2.grid(row="3", column="1")
button3.grid(row="3", column="2")
button4.grid(row="2", column="0")
button5.grid(row="2", column="1")
button6.grid(row="2", column="2")
button7.grid(row="1", column="0")
button8.grid(row="1", column="1")
button9.grid(row="1", column="2")
button0.grid(row="4", column="1")
buttonadd.grid(row="1", column="3")
buttonsub.grid(row="2", column="3")
buttondiv.grid(row="4", column="2")
buttonmul.grid(row="4", column="0")
buttoneq.grid(row="4", column="3")
buttonclear.grid(row="3", column="3", rowspan=1, sticky="NS")



root.mainloop()
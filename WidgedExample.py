import tkinter
from tkinter import IntVar

from numba.core.typing.builtins import Print

window=tkinter.Tk()
window.title("Hello World")
window.minsize(600,600)
window.config(padx=50, pady=50) #padx ve pady gorunumler arasında bosluk bırakır
#Label
label= tkinter.Label(window, text="Hello World", bg="white", fg="black")
label.pack()
#button
def button_clicked():
    print(textbox.get("1.0", "end-1c")) # 1 DEDİĞİ HANGİ SATIRDAN BASLADIĞI YABUNDAKIDE KAREKTER SAYISI
button = tkinter.Button(text="Click me", command=button_clicked)
label.config(width=10, height=10)
button.pack()
#entry
entry = tkinter.Entry(width=10)
entry.pack()
#text
textbox = tkinter.Text(width=50, height=10) #uzun yazı girilir. ve functan cagırılırken index degeri verilir
textbox.focus() #fare ımlecını buradan cagırabiliriz
textbox.pack()
#scale
def MyScaleSelected(value):
    print(value)
MyScale= tkinter.Scale(from_=0, to=100,command=MyScaleSelected) #10 DAN 20  KADAR OLAN BİR BUTON CIKARAR DEGER VCERMEK ZORUNDAYIZ
MyScale.pack()

#MYSpınbox
def myspinbox():
    print(my_spinbox.get())
my_spinbox=tkinter.Spinbox(from_=0,to=50,command=myspinbox)
my_spinbox.pack()


#checkbutton
def checkButtonSelected():
    print(checkstate.get())
checkstate= IntVar() #bu bir fonksıyonudr seıldıyse 1 seçilmedıyse 0 dır
Mycheckbutton=tkinter.Checkbutton(text="Check",variable=checkstate,command=checkButtonSelected)
Mycheckbutton.pack()


#RadioButton
def radio_selected():
    print(radio.get())
radio= IntVar()
radio_checkout=IntVar()
MyRadioButton=tkinter.Radiobutton(text="Radio",variable=radio,value=10, command=radio_selected)
MyRadioButton2=tkinter.Radiobutton(text="Radio2",variable=radio,value=20, command=radio_selected)
MyRadioButton.pack()
MyRadioButton2.pack()


#listbos-x

def radio_selected(value=None):
    print("Radio selected:", value)

My_listbox=tkinter.Listbox(width=50,height=10)
namelist=["atil","talip","berkan","umut"]
for name in range(len(namelist)):
    My_listbox.insert(name,namelist[name])
My_listbox.bind("<<ListboxSelect>>",radio_selected)
My_listbox.pack()
My_listbox.pack()
window.mainloop()


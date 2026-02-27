import tkinter
def click_me():
    user_input=my_entry.get()
    print(user_input)
#window
window=tkinter.Tk()
window.title("TK Learning")
window.minsize(700,800)


#label

my_label=tkinter.Label(text="Hello World",font=("Arial",30,"italic"))
my_label.config(bg="white",fg="black")
#my_label.pack() #konumlandırmamıza yarar.
#my_label.place(x=10,y=10) #koordinat vererek nereye konumlandıracağımıza bakarız
my_label.grid(row=0,column=0)


#button
my_button=tkinter.Button(text="Click me",command=click_me) #eger baska bir func tanımlayacaksak bu kodun ustunde tanımlamamız lazım
#my_button.update()
#print(my_button.winfo_height())
#my_button.pack()
#my_button.place(x=350,y=400)
my_button.grid(row=1,column=0) #grid kolonlar halinde konumlandırmamamıza yarar



#entry
my_entry=tkinter.Entry(width=20)
#my_entry.pack()
my_entry.grid(row=2,column=0)

window.mainloop()
import tkinter

from numba.core.ir import Global

window = tkinter.Tk()
window.title("Vucut Kitle Endeksi Hesaplama")
window.minsize(400, 300)
def Hesapla():
    try:
        x = int(my_entry.get())
        y = float(my_entry2.get())
        Endex = y**2
        SONUC = x / Endex
        if y > 3:
            print("Lütfen boyunuzu metre cinsinden giriniz")
            return
        if SONUC < 18.5:
            print(f"Vucut Kitle Endeksi Hesaplama sonucunuz: {SONUC} çok zayıfsınız")
        elif 18.5 <= SONUC <= 25:
            print(f"Vucut Kitle Endeksi Hesaplama sonucunuz: {SONUC} ideal kilodasınız")
        elif 25 <= SONUC <= 30:
            print(f"Vucut Kitle Endeksi Hesaplama sonucunuz: {SONUC} ideal kilonun üzerindesin")
        elif 30 <= SONUC <= 40:
            print(f"Vucut Kitle Endeksi Hesaplama sonucunuz: {SONUC} obezsin")
    except ValueError:
        print("Lütfen ağırlığınızı sayı olarak ve boyunuzu metre cinsinden giriniz (örn: 1.75)")

#label
mylabel=tkinter.Label(text="Vucut Kitle Endeksi Hesaplama",font=("Arial",10))
mylabel.pack()

mylabel2=tkinter.Label(text="Ağırlığınızı Giriniz",font=("Arial",10))
mylabel2.place(x=140,y=70)


mylabel3=tkinter.Label(text="Boyunuzu Giriniz",font=("Arial",10))
mylabel3.place(x=140,y=120)
#button

my_button=tkinter.Button(text="Hesapla",command=Hesapla)
my_button.place(x=180,y=200)

#entry
my_entry=tkinter.Entry(width=50,font=("Arial",7))
my_entry.place(x=80,y=90)

my_entry2=tkinter.Entry(width=50,font=("Arial",7))
my_entry2.place(x=80,y=150)

window.mainloop()

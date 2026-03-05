import tkinter as tk
from deep_translator import GoogleTranslator


def yeni_dosya():

    print("Yeni dosya oluşturuldu.")

def kaydet():
    print("Dosya kaydedildi.")

def hakkinda():
    print("Bu bir Tkinter menü örneğidir.")


def Translatebutton():
    text = MyText.get("1.0", "end-1c")

    ukrainian_alphabet = "АаБбВвГгҐґДдЕеЄєЖжЗзИиІіЇїЙйКкЛлМмНнОоПпРрСсТтУуФфХхЦцЧчШшЩщЬьЮюЯя"

    # Ukraynaca mı kontrol et
    if any(char in ukrainian_alphabet for char in text):
        translate = GoogleTranslator(source="uk", target="tr").translate(text)
        MyText2.delete("1.0","end")
        MyText2.insert("1.0",translate)
        with open("translate.txt","a",encoding="UTF-8") as f:
            f.write(f"{translate} \n")

    else:
        translate = GoogleTranslator(source="tr", target="uk").translate(text)
        MyText2.delete("1.0","end")
        MyText2.insert("1.0",translate)
        with open("translatetr.txt","a",encoding="UTF-8") as f:
            f.write(f"{translate} \n")



window=tk.Tk()
window.config(width=400,height=600,background="white")
window.title("Translater")
FONT=("Verdana",12,"bold")
#Arayüz
photo = tk.PhotoImage(file="photo.png")
smallerphoto = photo.subsample(5,5)
ResimLabel=tk.Label(window,image=smallerphoto,bg="white")
ResimLabel.pack()
#MENU
MyMenu=tk.Menu(window)

# "Dosya" menüsü
dosya_menu = tk.Menu(MyMenu, tearoff=0)
dosya_menu.add_command(label="Yeni", command=yeni_dosya)
dosya_menu.add_command(label="Kaydet", command=kaydet)
dosya_menu.add_separator()
dosya_menu.add_command(label="Çıkış", command=window.quit)
MyMenu.add_cascade(label="Dosya", menu=dosya_menu)

# "Yardım" menüsü
yardim_menu = tk.Menu(MyMenu, tearoff=0)
yardim_menu.add_command(label="Hakkında", command=hakkinda)
MyMenu.add_cascade(label="Yardım", menu=yardim_menu)

# Menü çubuğunu pencereye ekle
window.config(menu=MyMenu)

MyText=tk.Text(height=5,width=40,bg="white")
MyText.pack()

MyText2=tk.Text(height=5,width=40,bg="white")
MyText2.pack()


MyButton=tk.Button(text="Çevir & перекласти",command=Translatebutton)
MyButton.pack()


window.mainloop()
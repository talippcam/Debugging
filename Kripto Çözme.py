from PIL import Image, ImageTk
import tkinter
from cryptography.fernet import Fernet
from tkinter import messagebox

window = tkinter.Tk()
window.title("Top Secret")
window.minsize(400, 700)
window.config(padx=30, pady=30)


from cryptography.fernet import Fernet

def Kripto():
    # Kullanıcıdan mesajı al
    mesaj_Adı = MyEntry.get()
    sifrenilecekMesaj = MyText.get("1.0", "end-1c")
    TokenKey = MyEntry2.get()

    # Mesajı dosyaya yaz
    with open("nba.csv", "w", encoding="utf-8") as file:
        file.write(sifrenilecekMesaj)

    # Dosyayı binary olarak oku
    with open("nba.csv", "rb") as file:
        original = file.read()

    # 🔑 Kullanıcının girdiği anahtarı byte'a çevir
    key = TokenKey.encode()

    # 🔐 Fernet nesnesi oluştur
    fernet = Fernet(key)

    # Şifreleme (DOĞRU KULLANIM)
    encrypted = fernet.encrypt(original)

    # Şifrelenmiş veriyi yaz
    with open("nba_encrypted.csv", "wb") as encrypted_file:
        encrypted_file.write(encrypted)

    print("Mesaj şifrelendi ve nba_encrypted.csv dosyasına yazıldı.")
    try:
        key = TokenKey.encode()
        fernet = Fernet(key)
    except ValueError:
        print("Geçersiz anahtar! Lütfen doğru Fernet anahtarı girin.")
        return
    if MyEntry.get() == "":
        messagebox.showwarning("Uyarı lütfen bir değer giriniz")
    else:
        messagebox.showinfo("Bilgi", "Giriş kabul edildi.")

def Decrypt():
    TokenKey = MyEntry2.get()

    try:
        key = TokenKey.encode()
        fernet = Fernet(key)
    except ValueError:
        print("Geçersiz anahtar formatı!")
        return

    try:
        with open("nba_encrypted.csv", "rb") as enc_file:
            encrypted = enc_file.read()

        decrypted = fernet.decrypt(encrypted)

        # Text alanını temizle
        MyText.delete("1.0", tkinter.END)

        # Çözülen mesajı ekrana yaz
        MyText.insert("1.0", decrypted.decode("utf-8"))

        print("Mesaj başarıyla çözüldü.")

    except:
        print("Hatalı anahtar veya bozuk dosya!")


# Resmi yükle ve yeniden boyutlandır
img = Image.open("topsecret.jpg")  # Dosya adını kontrol et
img = img.resize((100, 100))       # Boyutu burada ayarlayabilirsin
resim = ImageTk.PhotoImage(img)

etiket = tkinter.Label(window, image=resim)
etiket.place(x=110, y=20)  # Konumunu da ayarlayabilirsin


#Uygulama İçeriği
Enter_input_label = tkinter.Label(text="Enter Your Messages", font=("Arial", 12))
Enter_input_label.place(x=90, y=150)

MyEntry = tkinter.Entry(width=50, font=("Arial", 7))
MyEntry.place(x=40, y=175)

Enter_input_label2 = tkinter.Label(text="Enter Your Secret", font=("Arial", 12))
Enter_input_label2.place(x=90, y=190)

MyText= tkinter.Text(width=50, height=20, font=("Arial", 7))
MyText.place(x=40, y=220,)
text_content = MyText.get("1.0", "end-1c")  # kullanıcıdan gelen metin

Enter_input_label2= tkinter.Label(text="Enter Your Masterkey", font=("Arial", 12))
Enter_input_label2.place(x=90, y=470)

MyEntry2 = tkinter.Entry(width=50, font=("Arial", 7))
MyEntry2.place(x=40, y=500)

MyButton= tkinter.Button(text="Save & Encriypt",command=Kripto) #buraya func girilecek
MyButton.place(x=120,y=590)

MyButton2= tkinter.Button(text="Decrypt",command=Decrypt) #buraya func girilecek
MyButton2.place(x=140,y=620)
window.mainloop()
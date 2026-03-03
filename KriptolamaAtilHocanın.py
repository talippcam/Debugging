import tkinter as tk
from tkinter import messagebox
import base64
def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)



def save_Encription():
    title = TitleEntry.get()
    message = inputtext.get("1.0", "end-1c")
    masterkey = mastersecretinput.get()

    if len(title) == 0 or len(message) == 0 or len(masterkey) == 0:
        messagebox.showwarning("Error", "Please enter all required information")
    else:
        messages_encript = encode(masterkey, message)

        try:
            with open("C:/Users/AZMAN/Desktop/Kripto/Mysecret.txt", "a") as datafile:
                datafile.write(f"\n{title}\n{messages_encript}")
        except FileNotFoundError:
            with open("C:/Users/AZMAN/Desktop/Kripto/Mysecret.txt", "w") as datafile:
                datafile.write(f"\n{title}\n{messages_encript}")
        finally:
            TitleEntry.delete(0, "end")
            inputtext.delete("1.0", "end")
            mastersecretinput.delete(0, "end")

def Decrypt():
    messages_encript = inputtext.get("1.0", "end-1c")
    masterkey = mastersecretinput.get()
    try:
        if len(messages_encript) == 0 or len(masterkey) == 0:
            messagebox.showwarning("Error", "Please enter all required information")
        else:
            messages_decriıted = decode(masterkey, messages_encript)
            inputtext.delete("1.0", "end")
            inputtext.insert("1.0",messages_decriıted)
    except:
        messagebox.showwarning("Error", "Please enter all required information")








FONT=("Times New Roman", 10,"italic")
window = tk.Tk()
window.title("Secret Notes")
window.config(padx=30, pady=30)

photo = tk.PhotoImage(file="photo.png")
smallerphoto = photo.subsample(20, 20)

photoLabel = tk.Label(window, image=smallerphoto)
photoLabel.pack()

TitleİnfoLabel = tk.Label(window, text="Secret Notes", font=FONT)
TitleİnfoLabel.pack()

TitleEntry = tk.Entry(window, width=30, font=FONT)
TitleEntry.pack()

inputYourLabel = tk.Label(window, text="Enter your secret", font=FONT)
inputYourLabel.pack()

inputtext = tk.Text(window, width=30, font=FONT)
inputtext.pack()

mastersecretlabel = tk.Label(window, text="Enter your masterkey", font=FONT)
mastersecretlabel.pack()

mastersecretinput = tk.Entry(window, width=30, font=FONT)
mastersecretinput.pack()

SaveButton = tk.Button(text="Save&Encrit",command=save_Encription)
SaveButton.pack()

DecriptButton = tk.Button(text="Decrypt",command=Decrypt)
DecriptButton.pack()

window.mainloop()
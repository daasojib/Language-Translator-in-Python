import asyncio
import tkinter as tk
from tkinter import ttk,messagebox
from googletrans import Translator,LANGUAGES


language_name = list(LANGUAGES.values())
language_key = list(LANGUAGES.keys())

async def translate():
    try:
        txt = text1.get(1.0,tk.END).strip()

        c1 = combo.get()

        if txt:
            pos = language_name.index(c1)
            c1_code = language_key[pos]
            translator = Translator()
            result = await translator.translate(txt, dest = c1_code)

            text2.delete(1.0,tk.END)
            text2.insert(1.0,result.text)
        else:
            messagebox.showwarning("Input Error","Please enter a valid text to translate!!")
    except Exception as exp:
        messagebox.showerror("Translation Error",str(exp))


root = tk.Tk()
root.title("Mr.Das language Translator")
root.minsize(700,600)
root.configure(bg="#f4f6fb")
root.resizable(False,False)

root.option_add("*TCombobox*Listbox.font",("normal",15))
root.option_add("*TCombobox.font",("normal",15))  

text1 = tk.Text(root,font=('normal',15), padx=10,pady=10)
text1.place(width=600,height=200, x=50,y=50)

combo = ttk.Combobox(root,values=language_name,state='readonly')
combo.place(x=300,y=277)
combo.set("Choose Your Language")

button = tk.Button(root,text="Translate",font =("normal",15),bg="pink",command= lambda:asyncio.run(translate()))
button.place(x=550,y=270)

text2 = tk.Text(root,font=('normal',15), padx=10,pady=10)
text2.place(width=600, height=200, x=50,y=350)


root.mainloop()

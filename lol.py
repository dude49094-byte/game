from tkinter import *
import random
import time
a=random.randint(1,100)
root=Tk()
root["bg"]="gray"
root.title("game")
def ok():
    global lab
    user=ent.get()
    if int(user)>a:
        lab.configure(text="smaller")
    elif int(user)<a:
        lab.configure(text="bigger")
    else:
        lab.configure(text="you won!")
    ent.delete(0,END)
    time.sleep(0.67)
btn=Button(root,text="press",command=ok)
btn.pack()
ent=Entry(root)
ent.pack()
lab=Label(root,text="bigger or smal")
lab.pack()
root.mainloop()
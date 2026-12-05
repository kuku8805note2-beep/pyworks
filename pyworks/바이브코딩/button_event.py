
from tkinter import *

def click():
    print("버튼 클릭")
    lbl.config(text="안녕하세요")

root = Tk()
root.title("버튼 이벤트")
root.geometry("200x100")

Button(root, text="클릭"command=click).pack(pady=10)
lbl = Label(root, text="")
lbl.pack()
root.mainloop()

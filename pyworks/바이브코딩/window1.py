

# py Qty

from tkinter import * 

root = Tk() # 클래스를 객체 생성 - 기본 창 생성 

root.title("첫 gui 프로그램")
root.geometry("200x100")

Button(root, text ="안녕").pack(pady=10)
Label(root, text = "확인").pack()



root.mainloop()


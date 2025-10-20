from tkinter import *
from tkinter import ttk
from tkinter import messagebox

root = Tk()
cay_list = {"CÀ CHUA":'r', "XÀ LÁCH":'g', "VIỆT QUẤT":'b'}
combo = ttk.Combobox(root,values=list(cay_list.keys()))
combo.pack()


def send_led():
    cay = combo.get()
    if not cay:
        messagebox.showwarning("Thông báo", "Chưa chọn loại cây.")
        return
    print(cay_list.get(cay, 'r'))
Button(root,text="submit",command=send_led).pack()
root.mainloop()


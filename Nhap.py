from tkinter import *
root = Tk()

users = ["Tuan","Quan","Lam","Toan"]
x = IntVar()
userImages = PhotoImage(file="users.png")
def read():
    print(x.get())
    print(users[x.get()])
for i in range(len(users)):
    radio = Radiobutton(root,
                        text=users[i],
                        variable=x,
                        value=i,
                        image= userImages,
                        compound='top',
                        bg= "#FF1818",
                        indicatoron=0,
                        command= read
                        )
    radio.grid(row= 0, column=i)

    
root.mainloop()
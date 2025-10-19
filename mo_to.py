# app_with_register.py
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import serial
import json
import os
import time
import datetime

# Set up
SERIAL_PORT = 'COM9'
BAUDRATE = 9600
invalid_char = "~`!@#$%^&*()/|{][]\}.,/?':;"
cay_list = {
            "CÀ CHUA":'r',
            "XÀ LÁCH":'g',
            "VIỆT QUẤT":'b'
}
users = ["Tuấn","Quân","Khang","Toàn","Dũng"]

arduino = None
try:
    arduino = serial.Serial(port=SERIAL_PORT, baudrate=BAUDRATE, timeout=1)
    time.sleep(2)
except Exception as e:
    print("Không thể kết nối Arduino:", e)
    arduino = None

LOG_FILE = "taikhoan.json"
PPASS_FILE = "pripass.json"

def load_accounts():
    if not os.path.exists(LOG_FILE):
        return []
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            else:
                return []
    except Exception:
        return []

def save_account(user: str, password: str) -> bool:
    accounts = load_accounts()
    for acc in accounts:
        if acc.get("user") == user:
            return False
    accounts.append({"user": user, "passw": password})
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(accounts, f, indent=4, ensure_ascii=False)
    return True

def load_Ppass():
    if not os.path.exists(PPASS_FILE):
        return []
    try:
        with open(PPASS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            else:
                return []
    except Exception:
        return []

def save_pass(ppass: str) -> bool:
    pripass = load_Ppass()
    for pp in pripass:
        if pp.get("ppass") == ppass:
            return False
    pripass.append({"ppass": ppass})
    with open(PPASS_FILE, "w", encoding="utf-8") as f:
        json.dump(pripass, f, indent=4, ensure_ascii=False)
    return True

def check_ppass(ppass: str) -> bool:
    pripass = load_Ppass()
    ppp = ppass
    for pp in pripass:
        if pp.get("ppass") == ppp:
            return True
    return False

def check_login(user: str, password: str) -> bool:
    accounts = load_accounts()
    hp = password
    for acc in accounts:
        if acc.get("user") == user and acc.get("passw") == hp:
            return True
    return False

#Log in
class LoginFrame(Frame):
    def __init__(self, master, show_users_frame):
        super().__init__(master)
        self.master = master
        self.show_users_frame = show_users_frame
        self.create_widgets()

    def create_widgets(self):
        no_frame = Frame(self)
        no_frame.grid(row=0, column=0,pady=20,padx=240)
        Label(no_frame, text="ĐĂNG NHẬP", font=("Arial", 22, "bold")).pack(side=LEFT)
        l3b_frame = Frame(self)
        l3b_frame.grid(row=1, column=0,pady=20)
        b4l_frame = Frame(self)
        b4l_frame.grid(row=2, column=0,pady=6)
        Label(l3b_frame, text="Username:", font=("Arial", 14)).pack(side=LEFT)
        Label(b4l_frame, text="Password:", font=("Arial", 14)).pack(side=LEFT)

        self.user_entry = Entry(l3b_frame, font=("Arial", 14))
        self.pass_entry = Entry(b4l_frame, show="*", font=("Arial", 14))
        self.user_entry.pack(side=LEFT)
        self.pass_entry.pack(side=LEFT)

        btn_frame = Frame(self)
        btn_frame.grid(row=3, column=0, columnspan=2, pady=20)
        Button(btn_frame, text="Sign In", width=12, command=self.sign_in).pack(side=LEFT, padx=20)
        Button(btn_frame, text="Sign Up (Đăng ký)", width=14, command=self.open_register_window).pack(side=LEFT, padx=20)

    def sign_in(self):
        user = self.user_entry.get().strip()
        password = self.pass_entry.get().strip()
        if not user or not password:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập username và password.")
            return
        if check_login(user, password):
            self.show_users_frame()
        else:
            messagebox.showerror("Lỗi", "Sai username hoặc password.")

    def open_register_window(self):
        RegisterWindow(self.master)

class Askpass(Toplevel):
    def __init__(self, master, openApp):
        super().__init__(master)
        self.title("Nhap Pass")
        self.geometry("360x220")
        self.resizable(False, False)
        self.ask_widgets()
        self.openApp = openApp
        # đặt focus vào cửa sổ đăng ký
        self.transient(master)
        self.grab_set()

    def ask_widgets(self):
        Label(self,text="Enter Password",font=("Arial", 16, "bold")).pack(pady=35,anchor='center')
        self.askEntry = Entry(self)
        self.askEntry.pack()
        Button(self,text="submit",font=("Arial", 16, "bold"),command=self.pass_in).pack()

    def pass_in(self):
        passw = self.askEntry.get()
        if not passw:
            mess = messagebox.askyesno("Thong Bao","Ban chua co mat khau muon tao khong?")
            if mess:
                addPass(self.master)
            else:
                self.destroy()
                self.openApp()
        if check_ppass(passw):
            self.destroy()
            self.openApp()
        else:
            messagebox.showerror("Lỗi", "Sai username hoặc password.")

class addPass(Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Đăng ký private pass")
        self.geometry("360x220")
        self.resizable(False, False)
        self.addP_widgets()
        # đặt focus vào cửa sổ đăng ký
        self.transient(master)
        self.grab_set()

    def addP_widgets(self):
        self.askEntry = Entry(self)
        self.askEntry.pack(pady=20,anchor='center')
        Button(self,text="Confirm",command=self.confirm).pack()

    def confirm(self):
        pp = self.askEntry.get()
        if not pp:
            messagebox.showwarning("canh cao","Không để trống")
            return
        if any(c in invalid_char for c in pp) or " " in pp:
            messagebox.showerror("canh cao","Không sài ký tự đặc biệt")
            return
        # if pw != pwc:
        #     messagebox.showerror("Mật khẩu xác nhận không khớp")
        #     return
        success = save_pass(pp)
        if not success:
            messagebox.showerror("canh cao","Mat khau khong hop le")
        else:
            messagebox.showinfo("Thành công")
            self.destroy()

# Sign up
class RegisterWindow(Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Đăng ký tài khoản")
        self.geometry("360x220")
        self.resizable(False, False)
        self.create_widgets()
        # đặt focus vào cửa sổ đăng ký
        self.transient(master)
        self.grab_set()

    def create_widgets(self):
        Label(self, text="ĐĂNG KÝ", font=("Arial", 16, "bold")).pack(pady=8)
        frm = Frame(self)
        frm.pack(pady=6, padx=20, fill="x")

        Label(frm, text="Username:", anchor="w").grid(row=0, column=0, sticky="w", pady=4)
        self.user_entry = Entry(frm)
        self.user_entry.grid(row=0, column=1, pady=40, padx=6)

        Label(frm, text="Password:", anchor="w").grid(row=1, column=0, sticky="w", pady=4)
        self.pass_entry = Entry(frm, show="*")
        self.pass_entry.grid(row=1, column=1, pady=4, padx=6)

        Label(frm, text="Confirm:", anchor="w").grid(row=2, column=0, sticky="w", pady=4)
        self.pass_confirm = Entry(frm, show="*")
        self.pass_confirm.grid(row=2, column=1, pady=4, padx=6)

        btn_frame = Frame(self)
        btn_frame.pack(pady=10)
        Button(btn_frame, text="Đăng ký", width=12, command=self.register).pack(side=LEFT, padx=8)
        Button(btn_frame, text="Hủy", width=8, command=self.cancel).pack(side=LEFT, padx=4)

    def register(self):
        user = self.user_entry.get().strip()
        pw = self.pass_entry.get()
        pwc = self.pass_confirm.get()
        if not user or not pw or not pwc:
            messagebox.showwarning("Không để trống")
            return
        if any(c in invalid_char for c in pw) or " " in pw:
            messagebox.showerror("Không sài ký tự đặc biệt")
            return
        if pw != pwc:
            messagebox.showerror("Mật khẩu xác nhận không khớp")
            return
        success = save_account(user, pw)
        if not success:
            messagebox.showerror("Tài khoản có rồi")
        else:
            messagebox.showinfo("Thành công", "Ok đăng nhập đi")
            self.destroy()

    def cancel(self):
        self.destroy()

class ArduinoFrame(Frame):
    def __init__(self, master):
        super().__init__(master)
        self.create_widgets()

    def create_widgets(self):
        Label(self, text="BẢNG ĐIỀU KHIỂN", font=("Arial", 18, "bold")).grid(row=0, column=0, columnspan=3, pady=8)
        self.label_temp = Label(self, text="Nhiệt độ: -- °C", font=("Arial", 12))
        self.label_hum = Label(self, text="Độ ẩm: -- %", font=("Arial", 12))
        self.label_temp.grid(row=1, column=0, padx=8,pady=6)
        self.label_hum.grid(row=1, column=1, padx=8,pady=6)

        Label(self, text="CHỌN CÂY:").grid(row=2, column=0 ,pady=6)
        Label(self, text="HẸN GIỜ TƯỚI: ").grid(row=6, column=0,pady=6)
        self.combo = ttk.Combobox(self,values=list(cay_list.keys()))
        self.combo.grid(row=2,column=1,pady=6)
        self.entry_time = Entry(self)
        self.entry_time.grid(row=6,column=1,pady=6)
        self.scaleFan = Scale(self, from_=100, to=0, orient='vertical')

        Button(self, text="Gửi LED", command=self.send_led).grid(row=3, column=0, pady=6)
        Button(self, text="Tắt LED", command=self.turn_off).grid(row=3, column=1, pady=6)
        Button(self, text="Blink", command=self.blink_led).grid(row=3, column=2, pady=6)

        Button(self, text="Đọc DHT", command=self.read_DHT).grid(row=4, column=0, pady=6)
        Button(self, text="Độ ẩm đất", command=self.read_soil).grid(row=4, column=1, pady=6)
        Button(self, text="Quạt", command= self.turn_fan).grid(row= 4, column=2, pady=6)
        Button(self, text="Off quạt", command= self.off_fan).grid(row= 4, column=3, pady=6)

    def send_command(self, cmd: bytes):
        if not arduino:
            messagebox.showerror("Lỗi", "Không kết nối Arduino.")
            return
        try:
            arduino.write(cmd)
        except Exception as e:
            messagebox.showerror("Lỗi", f"Gửi lệnh thất bại: {e}")

    def send_led(self):
        color = self.combo.get()
        print(color)
        if not color:
            messagebox.showwarning("Thông báo", "Nhập màu hoặc ID cho LED.")
            return
        self.send_command(f"3{color}".encode())

    def turn_off(self):
        self.send_command(b'4')

    def blink_led(self):
        self.send_command(b'6')

    def rem_thuan(self):
        self.send_command(b'7')

    def rem_nguoc(self):
        self.send_command(b'8')

    def rem_dung(self):
        self.send_command(b'9')

    def read_DHT(self):
        if not arduino:
            messagebox.showerror("Lỗi", "Không kết nối Arduino.")
            return
        try:
            arduino.write(b'5')
            self.after(300, self.update_DHT)
        except Exception as e:
            print("Lỗi gửi lệnh DHT:", e)

    def update_DHT(self):
        try:
            line = arduino.readline().decode().strip()
            if "," in line:
                t, h = line.split(",", 1)
                self.label_temp.config(text=f"Nhiệt độ: {t} °C")
                self.label_hum.config(text=f"Độ ẩm: {h} %")
            else:
                # nếu rỗng hoặc khác định dạng, không cập nhật
                print("Dòng nhận được (DHT):", repr(line))
        except Exception as e:
            print("Lỗi đọc DHT:", e)

    def read_soil(self):
        if not arduino:
            messagebox.showerror("Lỗi", "Không kết nối Arduino.")
            return
        try:
            arduino.write(b'1')
            self.after(300, self.update_soil)
        except Exception as e:
            print("Lỗi gửi lệnh soil:", e)

    def update_soil(self):
        try:
            line = arduino.readline().decode().strip()
            if ":" in line:
                parts = line.split(":", 1)
                value = parts[1].strip()
                self.label_hum.config(text=f"Độ ẩm đất: {value}")
            else:
                print("Dòng nhận được (Soil):", repr(line))
        except Exception as e:
            print("Lỗi đọc Soil:", e)

    # def set_alarm(self,alarm_time):
    #     alarm_time = self.entry_time.get()
    #     running = True

    #     while running:
    #         current_time = datetime.datetime.now().strftime("%H:%M:%S")
    #         if current_time == alarm_time:
    #             print("Da tuoi nuoc")

        
    #         time.sleep(1)
    def set_alarm(self):
        alarm_time = self.entry_time.get().strip()
        self.check_alarm(alarm_time)

    def check_alarm(self, alarm_time):
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print("Đã tưới nước!")
            self.send_command(b'7')
            return
        self.after(1000, lambda: self.check_alarm(alarm_time))

    def turn_fan(self):
        self.scaleFan.grid(row= 5, column=2, pady=6)

    def off_fan(self):
        self.scaleFan.grid_remove()

    def logout(self):
        # Quay lại màn hình login
        self.master.show_login_frame()

class Users(Frame):
    def __init__(self,master,show_arduino_frame):
        super().__init__(master)
        self.master = master
        self.show_arduino_frame = show_arduino_frame
        self.userImages = PhotoImage(file="users.png")
        self.x = IntVar()
        self.user_buttons = []
        self.users_widgets()

    def users_widgets(self):
        self.frm_1 = Frame(self)
        self.frm_1.pack(padx= 20,pady=6)
        frm_2 = Frame(self)
        frm_2.pack(pady=25, padx=45)
        self.title1=Label(self.frm_1,text= "Xin Chào, Ai Đang Sử Dụng?",font=("Arial",30,'bold'))
        self.title1.grid(row=0,column=0)
        for i in range(len(users)):
            radio = Radiobutton(frm_2,
                                text=users[i],
                                variable=self.x,
                                value=i,
                                image= self.userImages,
                                compound='top',
                                indicatoron=0,
                                command= self.checkb_openApp
                                )
            radio.grid(row= 1, column=i)
            self.user_buttons.append(radio)

    def Hola(self):
        self.title1.grid_forget()
        for btn in self.user_buttons:
            btn.grid_forget()
        Label(self.frm_1,text=f"Chào mừng quay lại {users[self.x.get()]}",font=("Pacifico",50,'italic')).grid(row=2,column=0,columnspan=2,pady=120)

    # check private pass trc khi vao:
    def checkb_openApp(self):
        Askpass(self.master,self.openApp)

    def openApp(self):
        self.Hola()
        self.after(4000,self.show_arduino_frame)
        
# app
class App(Tk):
    def __init__(self):
        super().__init__()
        self.geometry("620x320")
        self.resizable(False, False)

        # Frames
        self.login_frame = LoginFrame(self, self.show_users_frame)
        self.arduino_frame = ArduinoFrame(self)
        self.users_frame = Users(self,self.show_arduino_frame)
        # Hiển thị login lúc đầu
        self.login_frame.pack(fill="both", expand=True)

    def show_users_frame(self):
        self.login_frame.pack_forget()
        self.users_frame.pack(fill="both", expand=True)

    def show_arduino_frame(self):
        self.users_frame.pack_forget()
        self.arduino_frame.pack(fill="both", expand=True)

    def show_login_frame(self):
        self.arduino_frame.pack_forget()
        self.login_frame.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()
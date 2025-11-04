'''Form đăng nhập, tạo tài khoản và đổi mật khẩu'''

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pyodbc
from form_Menu import *

# Hàm kết nối SQL Server
def connect_db():

    try:
        conn = pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
            "DATABASE=DatPhong;"  # Đảm bảo cơ sở dữ liệu này đã tồn tại
            "Trusted_Connection=yes;"
        )
        return conn
    except Exception as e:
        messagebox.showerror("Lỗi kết nối", str(e))
        return None

# Lớp PlaceholderEntry
class PlaceholderEntry(tk.Entry):
    def __init__(self, master=None, placeholder="PLACEHOLDER", color='grey', *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.placeholder = placeholder
        self.placeholder_color = color
        self.default_fg_color = self['fg']
        self.bind("<FocusIn>", self.foc_in)
        self.bind("<FocusOut>", self.foc_out)
        self.put_placeholder()

    def put_placeholder(self):
        self.insert(0, self.placeholder)
        self['fg'] = self.placeholder_color

    def foc_in(self, *args):
        if self['fg'] == self.placeholder_color:
            self.delete('0', 'end')
            self['fg'] = self.default_fg_color

    def foc_out(self, *args):
        if not self.get():
            self.put_placeholder()

# Lớp SplashScreen
class SplashScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        #thời gian tắt flash
        self.after(3000, self.show_login_form)
        self.center_window()
        self.set_background("IMG\\flash_logo.png")

    def show_login_form(self):
        self.destroy()
        LoginForm().mainloop()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

    def set_background(self, image_path):
        self.bg_image = Image.open(image_path)
        self.bg_image = self.bg_image.resize((850, 500), Image.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.bg_label = tk.Label(self, image=self.bg_photo)
        self.bg_label.place(relwidth=1, relheight=1)
        self.bg_label.lower()

# Lớp LoginForm
class LoginForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Login Form")
        self.geometry("850x500")
        self.configure(bg="lightblue")
        self.setup_ui()
        self.center_window()

    def setup_ui(self):
        self.logo_image = Image.open("IMG\\logo.png")
        self.logo_image = self.logo_image.resize((400, 400), Image.LANCZOS)
        self.logo_photo = ImageTk.PhotoImage(self.logo_image)
        self.logo_label = tk.Label(self, image=self.logo_photo, bg="lightblue")
        self.logo_label.grid(row=0, column=0, rowspan=30, padx=20, pady=20)

        self.title_label = tk.Label(self, text="Đăng nhập", font=('Arial', 20), bg="lightblue")
        self.title_label.grid(row=9, column=2, pady=10, padx=20)

        self.username_entry = PlaceholderEntry(self, placeholder="Tài khoản", width=15, font=('Arial', 13))
        self.username_entry.grid(row=12, column=2, pady=10, padx=20)

        self.password_entry = PlaceholderEntry(self, placeholder="Mật khẩu", width=15, font=('Arial', 13), show='*')
        self.password_entry.grid(row=13, column=2, pady=10, padx=20)

        self.login_button = tk.Button(self, text="OK", command=self.login, bg="#4CAF50", fg="black", font=("Arial", 13))
        self.login_button.grid(row=14, column=2, pady=10, padx=20)

        self.create_account_label = tk.Button(self, text="Tạo tài khoản", command=self.show_create_account_form,
                                              bg="lightblue", fg="black", bd=0)
        self.create_account_label.grid(row=15, column=1, pady=10, padx=20)

        self.change_password_label = tk.Button(self, text="Đổi mật khẩu", command=self.show_change_password_form,
                                               bg="lightblue", fg="black", bd=0)
        self.change_password_label.grid(row=15, column=3, pady=10, padx=20)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            query = "SELECT * FROM UserInfo WHERE Username = ? AND Password = ?"
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            conn.close()
            if user:
                messagebox.showinfo("Thông báo", "Đăng nhập thành công!")
                self.destroy()
                HotelManagementMenu().mainloop()

            else:
                messagebox.showerror("Thông báo", "Tài khoản hoặc mật khẩu không đúng!")

    def show_create_account_form(self):
        self.destroy()
        CreateAccountForm().mainloop()

    def show_change_password_form(self):
        self.destroy()
        ChangePasswordForm().mainloop()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

# Lớp CreateAccountForm
class CreateAccountForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Create Account")
        self.minsize(850, 500)
        self.maxsize(850, 500)
        self.configure(bg="lightblue")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=2)

        self.logo_image = Image.open("IMG\\logo.png")
        self.logo_image = self.logo_image.resize((400, 400), Image.Resampling.LANCZOS)
        self.logo_photo = ImageTk.PhotoImage(self.logo_image)

        self.logo_label = tk.Label(self, image=self.logo_photo, bg="#f0f0f0")
        self.logo_label.grid(row=0, column=0, rowspan=30, padx=20, pady=20)

        self.title_label = tk.Label(self, text="Đăng ký", font=('Arial', 20), bg="lightblue")
        self.title_label.grid(row=9, column=1, pady=10, padx=20)

        self.new_username_entry = PlaceholderEntry(self, placeholder="Tài khoản", width=15, font=('Arial', 13))
        self.new_username_entry.grid(row=12, column=1, pady=10, padx=20)

        self.new_password_entry = PlaceholderEntry(self, placeholder="Mật khẩu", width=15, font=('Arial', 13), show='*')
        self.new_password_entry.grid(row=13, column=1, pady=10, padx=20)

        self.confirm_password_entry = PlaceholderEntry(self, placeholder="Nhập lại mật khẩu", width=15,
                                                       font=('Arial', 13), show='*')
        self.confirm_password_entry.grid(row=14, column=1, pady=10, padx=20)

        self.create_button = tk.Button(self, text="Tạo tài khoản", command=self.create_account, bg="#4CAF50",
                                       fg="white", font=("Arial", 13))
        self.create_button.grid(row=15, column=1, pady=10, padx=20)

        self.back_to_login_label = tk.Button(self, text="Bạn đã có tài khoản?", command=self.back_to_login,
                                             bg="lightblue", fg="black", bd=0, font=("Arial", 13))
        self.back_to_login_label.grid(row=16, column=1, pady=10, padx=20)
        self.center_window()

    def create_account(self):
        new_username = self.new_username_entry.get()
        new_password = self.new_password_entry.get()
        confirm_password = self.confirm_password_entry.get()
        if new_password != confirm_password:
            messagebox.showerror("Thông báo", "Mật khẩu không trùng khớp!")
            return
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            query_check = "SELECT Username FROM UserInfo WHERE Username = ?"
            cursor.execute(query_check, (new_username,))
            if cursor.fetchone():
                messagebox.showerror("Thông báo", "Tài khoản đã tồn tại!")
            else:
                query_insert = "INSERT INTO UserInfo (Username, Password) VALUES (?, ?)"
                cursor.execute(query_insert, (new_username, new_password))
                conn.commit()
                conn.close()
                messagebox.showinfo("Thông báo", "Tạo tài khoản thành công!")
                self.destroy()
                LoginForm().mainloop()
    def back_to_login(self):
        self.destroy()
        LoginForm().mainloop()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

# Lớp ChangePasswordForm
class ChangePasswordForm(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Change Password")
        self.minsize(850, 500)
        self.maxsize(850, 500)
        self.configure(bg="lightblue")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=2)

        self.logo_image = Image.open("IMG\\logo.png")
        self.logo_image = self.logo_image.resize((400, 400), Image.Resampling.LANCZOS)
        self.logo_photo = ImageTk.PhotoImage(self.logo_image)

        self.logo_label = tk.Label(self, image=self.logo_photo, bg="#f0f0f0")
        self.logo_label.grid(row=0, column=0, rowspan=30, padx=20, pady=20)

        self.title_label = tk.Label(self, text="Đổi mật khẩu", font=('Arial', 20), bg="lightblue")
        self.title_label.grid(row=9, column=1, pady=10, padx=20)

        self.username_entry = PlaceholderEntry(self, placeholder="Tài khoản", width=15, font=('Arial', 13))
        self.username_entry.grid(row=12, column=1, pady=10, padx=20)

        self.old_password_entry = PlaceholderEntry(self, placeholder="Mật khẩu cũ", show='*', width=15,
                                                   font=('Arial', 13))
        self.old_password_entry.grid(row=13, column=1, pady=10, padx=20)

        self.new_password_entry = PlaceholderEntry(self, placeholder="Mật khẩu mới", show='*', width=15,
                                                   font=('Arial', 13))
        self.new_password_entry.grid(row=14, column=1, pady=10, padx=20)

        self.confirm_new_password_entry = PlaceholderEntry(self, placeholder="Nhập lại mật khẩu mới", show='*',
                                                           width=15, font=('Arial', 13))
        self.confirm_new_password_entry.grid(row=15, column=1, pady=10, padx=20)

        self.change_password_button = tk.Button(self, text="Đổi mật khẩu", command=self.change_password, bg="#4CAF50",
                                                fg="white",font=("Arial", 13))
        self.change_password_button.grid(row=16, column=1, pady=10, padx=20)

        self.back_to_login_label = tk.Button(self, text="Quay về đăng nhập", command=self.back_to_login, bg="lightblue",
                                                fg="black", bd=0, font=("Arial", 13, "underline"))
        self.back_to_login_label.grid(row=17, column=1, pady=10, padx=20)

        self.center_window()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

    def change_password(self):
        username = self.username_entry.get()
        old_password = self.old_password_entry.get()
        new_password = self.new_password_entry.get()
        confirm_new_password = self.confirm_new_password_entry.get()
        if new_password != confirm_new_password:
            messagebox.showerror("Thông báo", "Mật khẩu không trùng khớp!")
            return
        conn = connect_db()
        if conn:
            cursor = conn.cursor()
            query_check = "SELECT * FROM UserInfo WHERE Username = ? AND Password = ?"
            cursor.execute(query_check, (username, old_password))
            if cursor.fetchone():
                query_update = "UPDATE UserInfo SET Password = ? WHERE Username = ?"
                cursor.execute(query_update, (new_password, username))
                conn.commit()
                conn.close()
                messagebox.showinfo("Thông báo", "Đổi mật khẩu thành công!")
                self.destroy()
                LoginForm().mainloop()
            else:
                messagebox.showerror("Thông báo", "Tài khoản hoặc mật khẩu cũ không đúng!")
                conn.close()
    def back_to_login(self):
        self.destroy()
        LoginForm().mainloop()


'''----Khởi chạy chương trình-----'''
if __name__ == "__main__":
    SplashScreen().mainloop()

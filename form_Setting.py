'''Form cài đặt'''
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # Sử dụng để chèn icon
from form_Login import *
import sys
class Setting(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Setting")
        self.minsize(850, 500)
        self.configure(bg="lightblue")

        button_frame = tk.Frame(self, bg="lightblue")
        button_frame.pack(pady=20)

        # Định nghĩa số cột và số hàng trong lưới
        self.num_columns = 3  # Số cột
        self.num_rows = 1  # Số hàng

        # Tạo các nút chức năng với icon
        self.create_icon_button(button_frame, "Đăng xuất", "IMG/logout.jpg", self.Logout, 2, 0)
        self.create_icon_button(button_frame, "Thoát", "IMG/thoat.jpg", self.Exit, 2,   1)
        self.create_icon_button(button_frame, "Trở về", "IMG/back.jpg", self.back_to_menu, 2, 2)


        self.center_window()

    def create_icon_button(self, parent, text, icon_path, command, row, column):
        """Hàm tạo một nút có chèn icon và căn đều theo lưới"""
        try:
            # Load icon từ file
            icon = Image.open(icon_path)
            icon = icon.resize((100, 100), Image.Resampling.LANCZOS)  # Cập nhật sử dụng LANCZOS
            icon_img = ImageTk.PhotoImage(icon)
        except Exception as e:
            print(f"Không thể tải icon: {icon_path}. Lỗi: {e}")
            icon_img = None

        # Tạo nút
        button = tk.Button(
            parent, text=text, image=icon_img, compound=tk.TOP,
            command=command, bg="white", fg="black", font=("Arial", 10, "bold")
        )
        button.icon = icon_img  # Giữ tham chiếu để không bị garbage collected

        # Căn chỉnh và đặt nút vào đúng vị trí trên lưới
        button.grid(row=row, column=column, padx=10, pady=10, sticky="nsew")

        # Đảm bảo mỗi cột và hàng có cùng kích thước
        parent.grid_columnconfigure(column, weight=1, uniform="equal")
        parent.grid_rowconfigure(row, weight=1, uniform="equal")

    # Các phương thức xử lý
    def Logout(self):
        self.destroy()
        while True:
            LoginForm().mainloop()

    def Exit(self):
        sys.exit()
    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')
    def back_to_menu(self):
        self.destroy()
        while True:
            HotelManagementMenu().mainloop()

if __name__ == "__main__":
    app = Setting()
    app.mainloop()

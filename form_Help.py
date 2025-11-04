'''Form trợ giúp'''
import tkinter as tk
from form_Menu import *

class HelpApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Trợ Giúp")
        self.geometry("600x400")
        self.configure(bg="lightblue")
        self.center_window()

        # Tạo một Label cho tiêu đề
        title_label = tk.Label(self, text="Hướng Dẫn Sử Dụng", font=("Arial", 16, "bold"), bg="lightblue")
        title_label.pack(pady=20)

        # Tạo một Text widget để hiển thị nội dung trợ giúp
        help_text = """
        Đây là ứng dụng đặt phòng khách sạn.

        1. Đăng nhập hoặc đăng ký tài khoản và mật khẩu.
        2. Các dịch vụ như đặt phòng và nhà hàng.
        3. Xem hóa đơn.
        4. Xem thông tin khách hàng.

        Phiên bản: 1.0.0.
        Phát triển bởi: Nguyễn Lý Anh Hào
        """

        help_label = tk.Label(self, text=help_text, justify="left", font=("Arial", 12), bg="lightblue", padx=20)
        help_label.pack(padx=20, pady=10)

        # Tạo nút để đóng cửa sổ trợ giúp
        close_button = tk.Button(self, text="Đóng", command=self.back_to_menu)
        close_button.pack(pady=20)

    def back_to_menu(self):
        self.destroy()
        while True:
                HotelManagementMenu().mainloop()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')


if __name__ == "__main__":
    # Khởi tạo và chạy ứng dụng trợ giúp
    help_app = HelpApp()
    help_app.mainloop()

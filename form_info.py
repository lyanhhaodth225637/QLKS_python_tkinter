'''Form thông tin khách hàng'''
import pyodbc
import tkinter as tk
from tkinter import messagebox, ttk
from form_Menu import *

class Infor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Thông Tin Khách Hàng")
        self.geometry("850x500")
        self.configure(bg="lightblue")

        # Tạo các widget
        self.create_widgets()
        self.center_window()

    def create_widgets(self):
        # Khung để chứa thông tin khách hàng
        self.treeview = ttk.Treeview(self, columns=(
            "ID_KH", "Ten", "SDT", "CCCD", "SoPhong", "LoaiPhong"), show="headings")
        self.treeview.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # Định dạng các cột
        self.treeview.heading("ID_KH", text="Mã Khách Hàng")
        self.treeview.heading("Ten", text="Tên Khách Hàng")
        self.treeview.heading("SDT", text="Số Điện Thoại")
        self.treeview.heading("CCCD", text="CCCD")
        self.treeview.heading("SoPhong", text="Số Phòng")
        self.treeview.heading("LoaiPhong", text="Loại Phòng")

        # Entry để nhập mã khách hàng hoặc CCCD
        self.search_label = tk.Label(self, text="Nhập Mã Khách Hàng hoặc CCCD:", font=("Arial", 20), bg="lightblue", fg="blue")
        self.search_label.pack(pady=10)

        self.search_entry = tk.Entry(self, width=30, font=("Arial", 15))
        self.search_entry.pack(pady=5)

        # Nút tìm kiếm
        self.search_button = tk.Button(self, text="Thông tin khách hàng",font=("Arial", 10), bg="#87CEFF", fg="black", command=self.search_customer)
        self.search_button.pack(pady=5)
        self.search_button = tk.Button(self, text="Trở về", command=self.back_to_menu)
        self.search_button.pack(pady=20)

    def get_customer_data(self, search_term):
        try:
            # Kết nối đến cơ sở dữ liệu
            conn = pyodbc.connect(
                "DRIVER={SQL Server};"
                "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
                "DATABASE=DatPhong;"
                "Trusted_Connection=yes;"
            )
            cursor = conn.cursor()

            # Câu lệnh SQL để tìm kiếm thông tin khách hàng
            query = """
            SELECT 
                k.ID_KH, 
                k.Ten, 
                k.SDT, 
                k.CCCD, 
                p.SoPhong, 
                p.LoaiPhong
            FROM KhachHang k
            LEFT JOIN Phong p ON p.ID_KH_phong = k.ID_KH
            LEFT JOIN DatMon dm ON dm.ID_KH_DatMon = k.ID_KH
            WHERE k.ID_KH = ? OR k.CCCD = ?;
            """

            cursor.execute(query, (search_term, search_term))
            results = cursor.fetchall()

            return results

        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra khi truy vấn dữ liệu: {str(e)}")
            return None
        finally:
            cursor.close()
            conn.close()

    def load_customer_data(self, customer_data):
        # Xóa dữ liệu cũ trên Treeview
        for row in self.treeview.get_children():
            self.treeview.delete(row)

        if customer_data:
            # Hiển thị dữ liệu vào Treeview
            for row in customer_data:
                # Làm sạch dữ liệu và loại bỏ ký tự thừa
                cleaned_row = [str(item).replace("(", "").replace(")", "").replace("'", "").strip() for item in row]
                self.treeview.insert("", "end", values=cleaned_row)
        else:
            messagebox.showinfo("Thông báo", "Không có dữ liệu khách hàng.")

    def search_customer(self):
        search_term = self.search_entry.get().strip()
        if not search_term:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập mã khách hàng hoặc CCCD để tìm kiếm.")
            return

        # Lấy dữ liệu khách hàng theo mã khách hàng hoặc CCCD
        customer_data = self.get_customer_data(search_term)

        # Hiển thị dữ liệu vào Treeview
        self.load_customer_data(customer_data)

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
    # Khởi tạo và chạy ứng dụng Tkinter
    app = Infor()
    app.mainloop()

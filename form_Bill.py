'''Form hóa đơn'''
import pyodbc
import tkinter as tk
from tkinter import messagebox
from form_Menu import *

class InvoiceApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Xuất Hóa Đơn")
        self.geometry("850x500")
        self.configure(bg="lightblue")  # Màu nền lightblue

        # Tạo PanedWindow để chia giao diện thành 2 cột
        self.paned_window = tk.PanedWindow(self, orient=tk.HORIZONTAL)
        self.paned_window.pack(fill=tk.BOTH, expand=True)

        # Tạo khung bên trái chứa button và entry
        self.left_frame = tk.Frame(self.paned_window, bg="lightblue", width=200)
        self.paned_window.add(self.left_frame)

        # Tạo khung bên phải chứa thông tin hóa đơn
        self.right_frame = tk.Frame(self.paned_window, bg="#DDDDDD")
        self.paned_window.add(self.right_frame)

        # Nhập mã khách hàng
        self.label_hd = tk.Label(self.left_frame, text="   HÓA ĐƠN   ", bg="lightblue", font=("Arial", 30), fg="blue")
        self.label_hd.pack(pady=10)
        self.label_id = tk.Label(self.left_frame, text="Nhập Mã Khách Hàng:", bg="lightblue")
        self.label_id.pack(pady=10)

        self.entry_id = tk.Entry(self.left_frame)
        self.entry_id.pack(pady=5)

        # Nút xuất hóa đơn
        self.button_create_hoadon = tk.Button(self.left_frame, text="Tạo hóa đơn", command=self.create_hoadon, bg="#9AC0CD")
        self.button_create_hoadon.pack(pady=10)
        self.button_hoadon = tk.Button(self.left_frame, text="Xuất Hóa Đơn", command=self.XuatHoaDon, bg="lightgreen")
        self.button_hoadon.pack(pady=10)
        self.button_back = tk.Button(self.left_frame, text="Trở về", command=self.back_to_menu)
        self.button_back.pack(pady=10)

        # Label hiển thị kết quả
        self.label_result = tk.Label(self.right_frame, text="", justify="left", font=("Arial", 10), bg="#DDDDDD")
        self.label_result.pack(pady=20)

        self.center_window()

    def ConnectData(self, customer_id):
        try:
            # Kết nối tới cơ sở dữ liệu
            conn = pyodbc.connect(
                "DRIVER={SQL Server};"
                "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
                "DATABASE=DatPhong;"
                "Trusted_Connection=yes;"
            )
            cursor = conn.cursor()

            # Câu lệnh SQL để xuất hóa đơn từ cơ sở dữ liệu theo mã khách hàng
            query = """
            SELECT 
                h.ID_HoaDon,                        -- ID hóa đơn
                h.ID_KH_HD,
                k.Ten AS TenKhachHang,               -- Tên khách hàng
                k.SDT AS SoDienThoai,                -- Số điện thoại của khách hàng
                p.SoPhong,                           -- Số phòng
                p.LoaiPhong,                         -- Loại phòng
                p.SoNgayDatPhong,                    -- Số ngày đặt phòng
                p.Gia AS GiaPhong,                   -- Giá phòng
                dm.LoaiMonAn,                        -- Loại món ăn
                dm.TenMon,                           -- Tên món ăn
                dm.SoLuong,                          -- Số lượng món ăn
                dm.GiaTien,                          -- Giá tiền món ăn
                h.TongTien,                          -- Tổng tiền hóa đơn
                h.NgayLap                            -- Ngày lập hóa đơn
            FROM HoaDon h
            JOIN KhachHang k ON h.ID_KH_HD = k.ID_KH
            LEFT JOIN Phong p ON p.ID_KH_phong = k.ID_KH
            LEFT JOIN DatMon dm ON dm.ID_KH_DatMon = k.ID_KH
            WHERE h.ID_KH_HD = ?;
            """

            # Thực thi truy vấn với ID khách hàng
            cursor.execute(query, customer_id)

            # Lấy kết quả
            result = cursor.fetchone()

            if result:
                return result
            else:
                return None
        except Exception as e:
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}")
        finally:
            cursor.close()
            conn.close()

    def XuatHoaDon(self):
        id_KH = self.entry_id.get()  # Lấy mã khách hàng từ ô nhập liệu
        if not id_KH:
            messagebox.showwarning("Cảnh báo", "Vui lòng nhập mã khách hàng!")
            return


        data = self.ConnectData(id_KH)  # Lấy dữ liệu từ cơ sở dữ liệu

        if data:
            # Trích xuất từng giá trị từ tuple kết quả
            ID_HoaDon, ID_KH_HD, TenKhachHang, SoDienThoai, SoPhong, LoaiPhong, SoNgayDatPhong, GiaPhong, LoaiMonAn, TenMon, SoLuong, GiaTien, TongTien, NgayLap = data

            # Hiển thị thông tin hóa đơn trong các label
            self.label_result.config(
                text=f"                            HÓA ĐƠN\n"
                     f"\n\n"
                     f"Mã hóa đơn: {ID_HoaDon}\n"
                     f"Khách hàng: {TenKhachHang}\n"
                     f"SĐT: {SoDienThoai}\n"
                     f"--------------------------------------------------------------------------------------------\n"
                     f"Số phòng: {SoPhong}\n"
                     f"Loại phong: {LoaiPhong}          -         Giá phòng: {GiaPhong}\\ngày\n"
                     f"Số ngày đặt: {SoNgayDatPhong} \n"
                     f"Tên món: {TenMon}    -   Số lượng: {SoLuong}     -      Giá tiền: {GiaTien}\\1\n"
                     f"===============================================\n"
                     f"Tổng tiền: {TongTien}\n"
                     f"\n\n\n"
                     f"Ngày lập hóa đơn: {NgayLap}"
            )
        else:
            messagebox.showinfo("Thông báo", "Không tìm thấy hóa đơn cho khách hàng này.")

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

    def create_hoadon(self):
        sql = """
               INSERT INTO HoaDon (ID_KH_HD, NgayLap, TongTien)
               SELECT ID_KH_HD, NgayLap, TongTien FROM View_HoaDon;
               """
        try:
            # Kết nối đến cơ sở dữ liệu
            conn = pyodbc.connect(
                "DRIVER={SQL Server};"
                "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
                "DATABASE=DatPhong;"
                "Trusted_Connection=yes;"
            )
            cursor = conn.cursor()

            # Thực thi câu lệnh SQL
            cursor.execute(sql)

            # Lưu thay đổi vào cơ sở dữ liệu
            conn.commit()

            # Hiển thị thông báo thành công
            messagebox.showinfo("Thông báo", "Hóa đơn đã được tạo thành công!")

        except Exception as e:
            # Hiển thị thông báo lỗi nếu có lỗi xảy ra
            messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}")

        finally:
            # Đảm bảo đóng kết nối và con trỏ
            cursor.close()
            conn.close()

        # Lưu thay đổi vào cơ sở dữ liệu
        conn.commit()
if __name__ == "__main__":
    # Khởi tạo và chạy ứng dụng Tkinter
    app = InvoiceApp()
    app.mainloop()

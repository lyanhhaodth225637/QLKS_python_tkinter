'''Form menu và Form đặt phòng'''
from form_Setting import *
from tkinter import messagebox
from PIL import Image, ImageTk  # Sử dụng để chèn icon
from form_Help import *
from form_Service import *
from form_info import *
from form_Bill import *

class HotelManagementMenu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hotel Management System")
        self.minsize(850, 500)
        self.configure(bg="lightblue")

        #label "chọn dịch vụ
        self.label = tk.Label(self, text="Chọn dịch vụ", font=("Arial", 30), fg="blue", bg="lightblue")
        self.label.pack(padx=10, pady=10)

        # Tạo frame để chứa các nút
        button_frame = tk.Frame(self, bg="lightblue")
        button_frame.pack(pady=20)

        # Định nghĩa số cột và số hàng trong lưới
        self.num_columns = 4  # Số cột
        self.num_rows = 2  # Số hàng

        # Tạo các nút chức năng với icon

        self.create_icon_button(button_frame, "Đặt phòng", "IMG/datphong.jpg", self.booking, 2, 0)
        self.create_icon_button(button_frame, "Ăn uống", "IMG/dichvu.jpg", self.DatMon, 2,   1)
        self.create_icon_button(button_frame, "Thông tin khách hàng", "IMG/ttkh.jpg", self.Info, 2, 2)
        self.create_icon_button(button_frame, "Hóa đơn", "IMG/hoadon.jpg", self.HoaDon, 3, 0)
        #self.create_icon_button(button_frame, "d", "food_service_icon.png", self.manage_food_services, 1, 1)
        self.create_icon_button(button_frame, "Cài đặt", "IMG/caidat.jpg", self.setting, 3, 1)
        self.create_icon_button(button_frame, "Trợ Giúp", "IMG/trogiup.jpg", self.Help, 3, 2)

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
    def booking(self):
        """Mở cửa sổ đặt phòng"""
        self.destroy()
        HotelManagementApp().mainloop()

    def Help(self):
        self.destroy()
        HelpApp().mainloop()

    def DatMon(self):
        self.destroy()
        FoodAndBeverageApp().mainloop()



    def Info(self):
        self.destroy()
        Infor().mainloop()


    def HoaDon(self):
        self.destroy()
        InvoiceApp().mainloop()

    def setting(self):
        self.destroy()
        Setting().mainloop()

    def center_window(self):
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        window_width = 850
        window_height = 500
        position_top = int(screen_height / 2 - window_height / 2)
        position_left = int(screen_width / 2 - window_width / 2)
        self.geometry(f'{window_width}x{window_height}+{position_left}+{position_top}')

#--------------------------------------------------------------

# Kết nối đến cơ sở dữ liệu SQL Server
def connect_db():
    try:
        connection = pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
            "DATABASE=DatPhong;"  # Đảm bảo cơ sở dữ liệu này đã tồn tại
            "Trusted_Connection=yes;"
        )
        return connection
    except Exception as e:
        messagebox.showerror("Database Error", f"Cannot connect to database: {e}")
        return None

class HotelManagementApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BooKing")
        self.attributes("-fullscreen", True)
        self.bind("<F11>", self.toggle_fullscreen)

        self.configure(bg="lightblue")

        # Database connection
        self.conn = connect_db()
        if not self.conn:
            self.destroy()
            return
        self.cursor = self.conn.cursor()

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=3)
        self.rowconfigure(0, weight=1)

        self.create_input_form()

        self.create_data_table()

        self.load_data()

        self.center_window()

    def toggle_fullscreen(self, event=None):
        current_state = self.attributes("-fullscreen")
        self.attributes("-fullscreen", not current_state)

    def create_input_form(self):
        #khung bên trái
        self.input_frame = tk.Frame(self, bg="lightblue", padx=10, pady=10)
        self.input_frame.grid(row=0, column=0, sticky="nsew")

        tk.Label(self.input_frame, text="Đặt phòng", bg="lightblue", fg="red", font=("Arial", 50)).grid(row=0, column=0, columnspan=2, sticky="w", pady=5)

        tk.Label(self.input_frame, text="Mã khách hàng ", bg="lightblue", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
        self.id_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.id_entry.grid(row=1, column=1, pady=5)

        tk.Label(self.input_frame, text="Họ và tên ", bg="lightblue", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.name_entry.grid(row=2, column=1, pady=5)

        tk.Label(self.input_frame, text="Số điện thoại ", bg="lightblue", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
        self.phone_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.phone_entry.grid(row=3, column=1, pady=5)

        tk.Label(self.input_frame, text="CCCD ", bg="lightblue", font=("Arial", 12)).grid(row=4, column=0, sticky="w", pady=5)
        self.cccd_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.cccd_entry.grid(row=4, column=1, pady=5)

        tk.Label(self.input_frame, text="Loại phòng", bg="lightblue", font=("Arial", 12)).grid(row=5, column=0, sticky="w", pady=5)
        self.room_type_var = tk.StringVar(value="Thường")
        self.standard_room_button = tk.Radiobutton(self.input_frame, text="Thường", variable=self.room_type_var, value="Thường", font=("Arial", 12), bg="lightblue", command=self.update_room_and_price)
        self.standard_room_button.grid(row=5, column=1, sticky="w", pady=5)
        self.vip_room_button = tk.Radiobutton(self.input_frame, text="VIP", variable=self.room_type_var, value="VIP", font=("Arial", 12), bg="lightblue", command=self.update_room_and_price)
        self.vip_room_button.grid(row=5, column=2, sticky="w", pady=5)

        tk.Label(self.input_frame, text="Số Phòng:", bg="lightblue", font=("Arial", 12)).grid(row=7, column=0, sticky="w", pady=5)
        self.room_combobox = ttk.Combobox(self.input_frame, font=("Arial", 12), state="readonly", width=10)
        self.room_combobox.grid(row=7, column=1, pady=5)

        tk.Label(self.input_frame, text="Số ngày", bg="lightblue", font=("Arial", 12)).grid(row=8, column=0, sticky="w", pady=5)
        self.songay_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.songay_entry.grid(row=8, column=1, pady=5)

        tk.Label(self.input_frame, text="Giá tiền:", bg="lightblue", font=("Arial", 12)).grid(row=9, column=0, sticky="w", pady=5)
        self.money_entry = tk.Entry(self.input_frame, font=("Arial", 12), width=10)
        self.money_entry.grid(row=9, column=1, pady=5)

        self.update_room_options()
        self.update_price()


        # Buttons
        self.add_button = tk.Button(self.input_frame, text="Thêm", font=("Arial", 12), bg="green", fg="black",
                                    command=self.add_entry)
        self.add_button.grid(row=10, column=0, pady=10, sticky="ew")

        self.edit_button = tk.Button(self.input_frame, text="Sửa", font=("Arial", 12), bg="blue", fg="black",
                                     command=self.edit_entry)
        self.edit_button.grid(row=10, column=1, pady=10, sticky="ew")

        self.delete_button = tk.Button(self.input_frame, text="Xóa", font=("Arial", 12), bg="red", fg="black",
                                       command=self.delete_entry)
        self.delete_button.grid(row=11, column=0, pady=10, sticky="ew")



        self.delete_button.grid(row=11, column=1, pady=10, sticky="ew")

        self.back_button = tk.Button(self.input_frame, text="Trở về", font=("Arial", 12),  fg="black",
                                     command=self.back_to_menu)
        self.back_button.grid(row=11, column=0, columnspan=1, pady=10, sticky="ew")

    # Tree view khung bên phải
    def create_data_table(self):
        self.data_frame = tk.Frame(self, bg="white", padx=10, pady=10)
        self.data_frame.grid(row=0, column=1, sticky="nsew")

        self.table = ttk.Treeview(self.data_frame, columns=("ID", "Ten", "SDT", "CCCD", "LoaiPhong", "SoPhong","SoNgayDatPhong", "Gia"), show="headings", height=10)
        self.table.heading("ID", text="Mã khách hàng")
        self.table.heading("Ten", text="Họ tên")
        self.table.heading("SDT", text="Số điện thoại")
        self.table.heading("CCCD", text="CCCD")
        self.table.heading("LoaiPhong", text="Loại phòng")
        self.table.heading("SoPhong", text="Số phòng")
        self.table.heading("SoNgayDatPhong", text="Số ngày ở")
        self.table.heading("Gia", text="Giá tiền\\ngày")
        self.table.pack(fill="both", expand=True)

        self.table.column("ID", width=100)
        self.table.column("Ten", width=200)
        self.table.column("SDT", width=150)
        self.table.column("CCCD", width=150)
        self.table.column("SoPhong", width=100)
        self.table.column("SoNgayDatPhong", width=100)
        self.table.column("ID", width=100)
        self.table.column("Gia", width=150)

        self.table.pack(fill="both", expand=True)

    def load_data(self):
        # Xóa tất cả các dòng hiện tại trong Treeview
        for item in self.table.get_children():
            self.table.delete(item)

        # Truy vấn dữ liệu kết hợp từ hai bảng
        query = """
        SELECT kh.ID_KH, kh.Ten, kh.SDT, kh.CCCD,
               p.SoPhong, p.LoaiPhong,p.SoNgayDatPhong, p.Gia
        FROM KhachHang kh
        JOIN Phong p ON kh.ID_KH = p.ID_KH_phong;
        """
        self.cursor.execute(query)

        # Thêm dữ liệu vào Treeview, xử lý ký tự thừa
        for row in self.cursor.fetchall():
            # Xử lý mỗi phần tử trong row để loại bỏ ký tự thừa
            cleaned_row = [str(item).replace("(", "").replace(")", "").replace("'", "").strip() for item in row]
            self.table.insert("", "end", values=cleaned_row)

    #thêm dữ liệu
    def add_entry(self):
        try:
            # Lấy dữ liệu từ các trường nhập liệu
            id = self.id_entry.get().strip()
            name = self.name_entry.get().strip()
            phone = self.phone_entry.get().strip()
            cccd = self.cccd_entry.get().strip()
            room = self.room_combobox.get().strip()
            price = self.money_entry.get().strip()
            romchoice = self.room_type_var.get()
            day = self.songay_entry.get().strip()

            # Kiểm tra nếu bất kỳ trường nào bị bỏ trống
            if not all([id, name, phone, cccd, room, price, romchoice, day]):
                tk.messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return

            # Kiểm tra định dạng SDT (10 số và bắt đầu bằng 0)
            if not phone.isdigit() or len(phone) != 10 or not phone.startswith('0'):
                tk.messagebox.showwarning("Cảnh báo", "Số điện thoại phải có 10 số và bắt đầu bằng số 0!")
                return

            # Kiểm tra định dạng CCCD (12 số)
            if not cccd.isdigit() or len(cccd) != 12:
                tk.messagebox.showwarning("Cảnh báo", "CCCD phải có đúng 12 số!")
                return

            # Kiểm tra xem SDT hoặc CCCD đã tồn tại chưa
            self.cursor.execute("SELECT * FROM KhachHang WHERE SDT = ? OR CCCD = ?", (phone, cccd))
            if self.cursor.fetchone():
                tk.messagebox.showerror("Lỗi", "Số điện thoại hoặc CCCD đã tồn tại!")
                return

            # Kiểm tra xem mã khách hàng và số phòng đã tồn tại chưa
            self.cursor.execute("SELECT * FROM KhachHang WHERE ID_KH = ?", (id,))
            if self.cursor.fetchone():
                tk.messagebox.showerror("Lỗi", "Mã khách hàng đã tồn tại!")
                return

            self.cursor.execute("SELECT * FROM Phong WHERE SoPhong = ?", (room,))
            if self.cursor.fetchone():
                tk.messagebox.showerror("Lỗi", "Số phòng đã được đặt!")
                return

            # Chèn dữ liệu vào bảng KhachHang
            query1 = "INSERT INTO KhachHang (ID_KH, Ten, SDT, CCCD) VALUES (?, ?, ?, ?)"
            self.cursor.execute(query1, (id, name, phone, cccd))
            self.conn.commit()

            # Chèn dữ liệu vào bảng Phong
            query2 = "INSERT INTO Phong (SoPhong, LoaiPhong, SoNgayDatPhong, Gia, ID_KH_Phong) VALUES (?, ?, ?, ?, ?)"
            self.cursor.execute(query2, (room, romchoice, day, price, id))
            self.conn.commit()

            # Cập nhật Treeview
            self.table.insert("", "end", values=(id, name, phone, cccd, room, romchoice, day, price))

            # Xóa trắng các trường nhập liệu
            self.clear_form()

            tk.messagebox.showinfo("Thành công", "Dữ liệu đã được thêm thành công!")
        except Exception as e:
            tk.messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

    def update_room_and_price(self):
        self.update_price()
        self.update_room_options()

    def update_price(self):
        price = "500000" if self.room_type_var.get() == "VIP" else "200000"
        self.money_entry.delete(0, tk.END)
        self.money_entry.insert(0, price)

    def update_room_options(self):
        rooms = ["P001", "P002", "P003", "P004", "P005"] if self.room_type_var.get() == "Thường" else ["P006", "P007", "P008", "P009","P010"]
        self.room_combobox['values'] = rooms
        #self.room_combobox.set(rooms[0])

    def center_window(self):
        self.geometry("1200x800")
        self.update()

    def edit_entry(self):
        try:
            selected_item = self.table.selection()
            if not selected_item:
                tk.messagebox.showwarning("Cảnh báo", "Vui lòng chọn khách hàng để chỉnh sửa!")
                return

            # Lấy dữ liệu từ các trường nhập liệu
            id = self.id_entry.get().strip()
            name = self.name_entry.get().strip()
            phone = self.phone_entry.get().strip()
            cccd = self.cccd_entry.get().strip()
            room = self.room_combobox.get().strip()
            romchoice = self.room_type_var.get()
            price = self.money_entry.get().strip()
            day = self.songay_entry.get().strip()

            # Kiểm tra nếu bất kỳ trường nào bị bỏ trống
            if not all([id, name, phone, cccd, room, price, romchoice, day]):
                tk.messagebox.showwarning("Cảnh báo", "Vui lòng điền đầy đủ thông tin!")
                return

            # Kiểm tra định dạng SDT và CCCD
            if not phone.isdigit() or len(phone) != 10 or not phone.startswith('0'):
                tk.messagebox.showwarning("Cảnh báo", "Số điện thoại phải có 10 số và bắt đầu bằng số 0!")
                return
            if not cccd.isdigit() or len(cccd) != 12:
                tk.messagebox.showwarning("Cảnh báo", "CCCD phải có đúng 12 số!")
                return

            # Kiểm tra trùng lặp SDT và CCCD
            self.cursor.execute("SELECT * FROM KhachHang WHERE (SDT = ? OR CCCD = ?) AND ID_KH != ?", (phone, cccd, id))
            if self.cursor.fetchone():
                tk.messagebox.showerror("Lỗi", "Số điện thoại hoặc CCCD đã tồn tại!")
                return

            # Cập nhật dữ liệu
            query = "UPDATE KhachHang SET Ten = ?, SDT = ?, CCCD = ? WHERE ID_KH = ?"
            self.cursor.execute(query, (name, phone, cccd, id))
            self.conn.commit()

            # Cập nhật Treeview
            self.table.item(selected_item, values=(id, name, phone, cccd, room, romchoice, day, price))

            tk.messagebox.showinfo("Thành công", "Dữ liệu đã được cập nhật!")
            self.clear_form()
        except Exception as e:
            tk.messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

    def delete_entry(self):
        try:
            # Lấy mục đã chọn trong Treeview
            selected_item = self.table.selection()
            if not selected_item:
                messagebox.showwarning("Cảnh báo", "Vui lòng chọn khách hàng để xóa!")
                return

            # Lấy thông tin từ mục đã chọn trong Treeview
            item = self.table.item(selected_item)
            id = item['values'][0]  # Giả sử ID_KH là giá trị đầu tiên trong dòng
            room = item['values'][4]  # Giả sử SoPhong là giá trị thứ 5 trong dòng

            # Xác nhận xóa
            confirm = messagebox.askyesno("Xác nhận",
                                          f"Bạn có chắc chắn muốn xóa khách hàng với ID {id} và phòng {room}?")
            if not confirm:
                return

            #Lệnh xóa dữ liệu từ bảng DatMon nếu có
            delete_datmon = "DELETE FROM DatMon WHERE ID_KH_DatMon = ?"
            self.cursor.execute(delete_datmon, (id,))
            self.conn.commit()

            # Lệnh xóa dữ liệu từ bảng KhachHang theo ID_KH (khóa chính)
            delete_KH = "DELETE FROM KhachHang WHERE ID_KH = ?"
            self.cursor.execute(delete_KH, (id,))
            self.conn.commit()

            # Lệnh xóa dữ liệu từ bảng Phong theo SoPhong và ID_KH_Phong
            delete_Phong = "DELETE FROM Phong WHERE SoPhong = ? "
            self.cursor.execute(delete_Phong, (room,))
            self.conn.commit()

            # Xóa dòng đã chọn trong Treeview
            self.table.delete(selected_item)

            messagebox.showinfo("Thành công", "Dữ liệu đã được xóa thành công!")

        except Exception as e:
            messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

    def clear_form(self):

        self.id_entry.delete(0,"end")
        self.name_entry.delete(0,"end")
        self.phone_entry.delete(0,"end")
        self.cccd_entry.delete(0,"end")
        self.room_combobox.delete(0,"end")
        #self.room_type_var.delete(0,"end")
        self.money_entry.delete(0,"end")
        self.songay_entry.delete(0,"end")

    def back_to_menu(self):
        self.destroy()
        while True:
            if self.back_button:
                HotelManagementMenu().mainloop()

    def is_valid_phone(self, phone):
        return phone.isdigit() and len(phone) == 10 and phone.startswith("0")

    # Hàm kiểm tra CCCD hợp lệ
    def is_valid_cccd(self, cccd):
        return cccd.isdigit() and len(cccd) == 12


if __name__ == "__main__":
    app = HotelManagementMenu()
    app.mainloop()

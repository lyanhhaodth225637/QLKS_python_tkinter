'''Form đặt món ăn và đồ uống'''
import tkinter as tk
from tkinter import ttk, messagebox
import pyodbc
from form_Menu import *
# Kết nối đến cơ sở dữ liệu SQL Server dịch vụ
def connect_db():
    try:
        connection = pyodbc.connect(
            "DRIVER={SQL Server};"
            "SERVER=DESKTOP-19CE35B\\SQLEXPRESS;"
            "DATABASE=DatPhong;"
            "Trusted_Connection=yes;"
        )
        return connection
    except Exception as e:
        messagebox.showerror("Database Error", f"k kết nối: {e}")
        return None

class FoodAndBeverageApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Booking - Menu Đồ Ăn Thức Uống")
        self.attributes("-fullscreen", True)
        self.bind("<F11>", self.toggle_fullscreen)
        self.configure(bg="lightblue")

        # Database connection
        self.conn = connect_db()
        if not self.conn:
            self.destroy()
            return
        self.cursor = self.conn.cursor()

        # Layout configuration
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=3)
        self.rowconfigure(0, weight=1)

        # Tạo giao diện
        self.create_input_form()
        self.create_data_table()

        # Load data từ cơ sở dữ liệu
        self.load_data()

        self.center_window()

    def toggle_fullscreen(self, event=None):
        current_state = self.attributes("-fullscreen")
        self.attributes("-fullscreen", not current_state)

    def create_input_form(self):
        """Khởi tạo giao diện nhập liệu."""
        self.input_frame = tk.Frame(self, bg="lightblue", padx=10, pady=10)
        self.input_frame.grid(row=0, column=0, sticky="nsew")

        tk.Label(self.input_frame, text="Đặt Món Ăn/Thức Uống", bg="lightblue", fg="red", font=("Arial", 20)).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=5)

        tk.Label(self.input_frame, text="Mã khách hàng:", bg="lightblue", font=("Arial", 12)).grid(row=1, column=0, sticky="w", pady=5)
        self.id_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.id_entry.grid(row=1, column=1, pady=5)

        tk.Label(self.input_frame, text="Loại món:", bg="lightblue", font=("Arial", 12)).grid(row=2, column=0, sticky="w", pady=5)

        self.item_type_var = tk.StringVar(value="Món ăn")
        self.food_button = tk.Radiobutton(self.input_frame, text="Món ăn", variable=self.item_type_var, value="Món ăn",
                                          font=("Arial", 12), bg="lightblue", command=self.update_menu)
        self.food_button.grid(row=2, column=1, sticky="w", pady=5)
        self.drink_button = tk.Radiobutton(self.input_frame, text="Thức uống", variable=self.item_type_var, value="Thức uống",
                                           font=("Arial", 12), bg="lightblue", command=self.update_menu)
        self.drink_button.grid(row=2, column=2, sticky="w", pady=5)

        tk.Label(self.input_frame, text="Chọn món:", bg="lightblue", font=("Arial", 12)).grid(row=3, column=0, sticky="w", pady=5)
        self.menu_combobox = ttk.Combobox(self.input_frame, font=("Arial", 12), state="readonly")
        self.menu_combobox.grid(row=3, column=1, pady=5)

        tk.Label(self.input_frame, text="Số lượng:", bg="lightblue", font=("Arial", 12)).grid(row=4, column=0, sticky="w", pady=5)
        self.quantity_entry = tk.Entry(self.input_frame, font=("Arial", 12))
        self.quantity_entry.grid(row=4, column=1, pady=5)

        tk.Label(self.input_frame, text="Giá tiền:", bg="lightblue", font=("Arial", 12)).grid(row=5, column=0, sticky="w", pady=5)
        self.price_entry = tk.Entry(self.input_frame, font=("Arial", 12), state="readonly")
        self.price_entry.grid(row=5, column=1, pady=5)

        self.add_button = tk.Button(self.input_frame, text="Thêm", font=("Arial", 12), bg="green", command=self.add_entry)
        self.add_button.grid(row=7, column=0, pady=10, sticky="ew")

        self.delete_button = tk.Button(self.input_frame, text="Xóa", font=("Arial", 12), bg="red", command=self.delete_entry)
        self.delete_button.grid(row=7, column=1, pady=10, sticky="ew")

        self.thanhtien_button = tk.Button(self.input_frame, text="Thành tiền", font=("Arial", 12), bg="blue", command=self.update_price)
        self.thanhtien_button.grid(row=6, column=0, columnspan=2, pady=10, sticky="ew")

        self.back_button = tk.Button(self.input_frame, text="Trở về", font=("Arial", 12), command=self.back_to_menu)
        self.back_button.grid(row=8, column=0, columnspan=2, pady=10, sticky="ew")

    def create_data_table(self):
        """Tạo bảng hiển thị dữ liệu."""
        self.data_frame = tk.Frame(self, bg="white", padx=10, pady=10)
        self.data_frame.grid(row=0, column=1, sticky="nsew")

        self.table = ttk.Treeview(self.data_frame, columns=("ID", "LoaiMon", "TenMon", "SoLuong", "Gia"), show="headings")
        self.table.heading("ID", text="Mã khách hàng")
        self.table.heading("LoaiMon", text="Loại món")
        self.table.heading("TenMon", text="Tên món")
        self.table.heading("SoLuong", text="Số lượng")
        self.table.heading("Gia", text="Giá tiền")

        self.table.pack(fill="both", expand=True)

    def load_data(self):
        # Xóa tất cả các dòng hiện tại trong Treeview
        for item in self.table.get_children():
            self.table.delete(item)

        # Truy vấn dữ liệu kết hợp từ hai bảng
        query = """
        SELECT d.ID_KH_DatMon, d.LoaiMonAn, d.TenMon, d.SoLuong, d.GiaTien
        FROM KhachHang kh
        JOIN DatMon d ON kh.ID_KH = d.ID_KH_DatMon;
        """
        self.cursor.execute(query)

        for row in self.cursor.fetchall():
            # Xử lý mỗi phần tử trong row để loại bỏ ký tự thừa nếu cần
            cleaned_row = [str(item).replace("(", "").replace(")", "").replace("'", "").strip() for item in row]
            self.table.insert("", "end", values=cleaned_row)

    def update_menu(self):
        """Cập nhật menu ComboBox."""
        item_type = self.item_type_var.get()
        menu_items = ["Bánh mì", "Cơm chiên", "Bún bò"] if item_type == "Món ăn" else ["Cà phê", "Nước ngọt", "Trà sữa"]
        self.menu_combobox['values'] = menu_items
        self.menu_combobox.set("")

    def update_price(self):
        """Tính tổng giá tiền."""
        try:
            quantity = int(self.quantity_entry.get())
            price = 100000 if self.item_type_var.get() == "Món ăn" else 50000
            total_price = quantity * price
            self.price_entry.config(state="normal")
            self.price_entry.delete(0, tk.END)
            self.price_entry.insert(0, f"{total_price} VND")
            self.price_entry.config(state="readonly")
        except ValueError:
            messagebox.showerror("Lỗi", "Số lượng không hợp lệ!")

    def add_entry(self):
        """Thêm mục mới vào cơ sở dữ liệu."""
        id = self.id_entry.get()
        item_name = self.menu_combobox.get()
        quantity = self.quantity_entry.get()
        price = self.price_entry.get().replace(" VND", "")  # Xóa "VND" khỏi giá trị nhập vào
        item_type = self.item_type_var.get()

        # Kiểm tra các trường dữ liệu
        if not all([id, item_name, quantity, price, item_type]):
            messagebox.showwarning("Lỗi", "Vui lòng nhập đủ thông tin.")
            return

        try:
            # Chuyển giá trị price từ chuỗi sang số nguyên
            price = int(price)

            # Câu lệnh SQL để thêm dữ liệu
            query = """INSERT INTO DatMon (ID_KH_DatMon, LoaiMonAn, TenMon, SoLuong, GiaTien) 
                       VALUES (?, ?, ?, ?, ?)"""

            # Thực thi câu lệnh SQL
            self.cursor.execute(query, (id, item_type, item_name, quantity, price))  # Thêm vào cơ sở dữ liệu

            # Lưu thay đổi vào cơ sở dữ liệu
            self.conn.commit()

            # Tải lại dữ liệu trong giao diện (ví dụ dùng Treeview)
            self.load_data()

            messagebox.showinfo("Thông báo", "Thêm thành công!")

        except Exception as e:
            # Xử lý lỗi nếu có
            messagebox.showerror("Lỗi", f"Mã khách hàng không tồn tại")


    def edit_entry(self):
        pass  # Đoạn này có thể phát     triển thêm sau

    # def delete_entry(self):
    #     pass

    def delete_entry(self):
        """Xóa một mục được chọn từ cơ sở dữ liệu."""
        try:
            # Lấy mục được chọn trong Treeview
            selected_item = self.table.selection()

            if not selected_item:
                messagebox.showwarning("Cảnh báo", "Vui lòng chọn một mục để xóa.")
                return

            # Lấy giá trị ID từ mục được chọn
            item_values = self.table.item(selected_item, "values")
            id_to_delete = item_values[0]  # ID nằm ở cột đầu tiên

            # Xác nhận xóa
            confirm = messagebox.askyesno("Xác nhận", f"Bạn có chắc chắn muốn xóa mã khách hàng {id_to_delete}?")
            if not confirm:
                return

            # Xóa mục khỏi cơ sở dữ liệu
            query = "DELETE FROM DatMon WHERE ID_KH_DatMon = ?"
            self.cursor.execute(query, (id_to_delete,))
            self.conn.commit()

            # Xóa mục khỏi Treeview
            self.table.delete(selected_item)

            messagebox.showinfo("Thành công", f"Đã xóa mã khách hàng {id_to_delete}.")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Không thể xóa dữ liệu: {e}")

    def center_window(self):
        width = 1280
        height = 720
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        position_top = int(screen_height / 2 - height / 2)
        position_right = int(screen_width / 2 - width / 2)
        self.geometry(f'{width}x{height}+{position_right}+{position_top}')
        self.mainloop()

    def back_to_menu(self):
        self.destroy()
        while True:
            if self.back_button:
                HotelManagementMenu().mainloop()

if __name__ == "__main__":
    app = FoodAndBeverageApp()

import tkinter as tk
from tkinter import messagebox

class Coffee:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price} VND"

class CoffeeShop:
    def __init__(self):
        self.coffee_menu = []
        self.sales = 0

    def add_coffee(self, coffee):
        self.coffee_menu.append(coffee)

    def sell_coffee(self, coffee_index, quantity):
        if 0 < coffee_index <= len(self.coffee_menu):
            coffee = self.coffee_menu[coffee_index - 1]
            total_price = coffee.price * quantity
            self.sales += total_price
            return f"Bán {quantity} cốc {coffee.name} với tổng giá {total_price} VND"
        else:
            return "Lựa chọn không hợp lệ."

    def get_sales(self):
        return self.sales

class CoffeeShopApp:
    def __init__(self, root, coffee_shop):
        self.root = root
        self.coffee_shop = coffee_shop
        self.root.title("Quản lý bán cà phê")

        # Giao diện chính
        self.create_widgets()

    def create_widgets(self):
        # Menu cà phê
        self.menu_label = tk.Label(self.root, text="Menu Cà Phê", font=("Arial", 14))
        self.menu_label.grid(row=0, column=0, columnspan=3, pady=10)

        self.menu_listbox = tk.Listbox(self.root, width=30, height=10)
        self.menu_listbox.grid(row=1, column=0, columnspan=3, padx=10, pady=10)

        for idx, coffee in enumerate(self.coffee_shop.coffee_menu, 1):
            self.menu_listbox.insert(tk.END, f"{idx}. {coffee}")

        # Số lượng cà phê
        self.quantity_label = tk.Label(self.root, text="Số lượng:")
        self.quantity_label.grid(row=2, column=0, pady=10)

        self.quantity_entry = tk.Entry(self.root)
        self.quantity_entry.grid(row=2, column=1)

        # Nút bán cà phê
        self.sell_button = tk.Button(self.root, text="Bán Cà Phê", command=self.sell_coffee)
        self.sell_button.grid(row=3, column=0, columnspan=3, pady=10)

        # Doanh thu
        self.sales_button = tk.Button(self.root, text="Xem Doanh Thu", command=self.show_sales)
        self.sales_button.grid(row=4, column=0, columnspan=3, pady=10)

    def sell_coffee(self):
        try:
            coffee_index = int(self.menu_listbox.curselection()[0]) + 1
            quantity = int(self.quantity_entry.get())
            message = self.coffee_shop.sell_coffee(coffee_index, quantity)
            messagebox.showinfo("Thông báo", message)
        except IndexError:
            messagebox.showerror("Lỗi", "Vui lòng chọn loại cà phê!")
        except ValueError:
            messagebox.showerror("Lỗi", "Vui lòng nhập số lượng hợp lệ!")

    def show_sales(self):
        total_sales = self.coffee_shop.get_sales()
        messagebox.showinfo("Doanh thu", f"Tổng doanh thu: {total_sales} VND")

def main():
    coffee_shop = CoffeeShop()

    # Thêm các loại cà phê vào menu
    coffee_shop.add_coffee(Coffee("Cà phê đen", 20000))
    coffee_shop.add_coffee(Coffee("Cà phê sữa", 25000))
    coffee_shop.add_coffee(Coffee("Cà phê latte", 30000))

    root = tk.Tk()
    app = CoffeeShopApp(root, coffee_shop)
    root.mainloop()

if __name__ == "__main__":
    main()

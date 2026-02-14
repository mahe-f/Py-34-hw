import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk  # Make sure Pillow is installed

class Restro:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant Management")
        self.root.geometry("600x600")

        # Load background image
        try:
            self.bg_image = Image.open("menu.jpg")
            self.bg_image = self.bg_image.resize((600, 600))  # fit window size
            self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load background image:\n{e}")
            self.bg_photo = None

        # Place background
        if self.bg_photo:
            self.bg_label = tk.Label(root, image=self.bg_photo)
            self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # Menu items
        self.menu_items = {
            "BURGER": 200,
            "PIZZA": 400,
            "LOADED FRIES": 250,
            "ALFREDO PASTA": 350
        }

        # Frame for widgets
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        ttk.Label(frame, text="Pizza Express Restaurant",
                  font=("Arial", 20, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        self.menu_quantity = {}

        # Menu item labels and entries
        for i, (item, price) in enumerate(self.menu_items.items(), start=1):
            ttk.Label(frame, text=f"{item} (Rs {price}):")\
                .grid(row=i, column=0, padx=10, pady=5, sticky='w')

            quantity_entry = ttk.Entry(frame, width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantity[item] = quantity_entry

        # Order button
        order_button = ttk.Button(frame, text="Place Order",
                                  command=self.place_order)
        order_button.grid(row=len(self.menu_quantity)+1,
                          column=0, columnspan=2, pady=15)

    def place_order(self):
        total_cost = 0
        order_summary = "Order Summary:\n"
        symbol = "Rs"

        for item, entry in self.menu_quantity.items():
            quantity = entry.get()
            if quantity.isdigit():
                quantity = int(quantity)
            else:
                quantity = 0

            price = self.menu_items[item]
            cost = quantity * price
            total_cost += cost

            order_summary += f"{item}: {quantity} x {symbol}{price} = {symbol}{cost}\n"

        order_summary += f"\nTotal: {symbol}{total_cost}"
        messagebox.showinfo("Bill", order_summary)


if __name__ == "__main__":
    root = tk.Tk()
    app = Restro(root)
    root.mainloop()

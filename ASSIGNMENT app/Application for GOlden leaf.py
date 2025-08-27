import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

#databse
users = {
    "admin": {"password": "admin123", "role": "admin"},
    "john": {"password": "john123", "role": "customer"}
}

books = {
    1: {"title": "The Great Gatsby", "price": 1500, "stock": 5},
    2: {"title": "To Kill a Mockingbird", "price": 2000, "stock": 3},
    3: {"title": "1984", "price": 1800, "stock": 4}
}

orders = []
approved_orders = []

#GUI Application
class BookstoreApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Golden Leaf Bookstore")
        self.current_user = None
        self.show_login_screen()

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    #Login / Signup
    def show_login_screen(self):
        self.clear_screen()
        tk.Label(self.root, text="Login to Bookstore", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        def handle_login():
            username = username_entry.get()
            password = password_entry.get()
            if username in users and users[username]["password"] == password:
                self.current_user = username
                role = users[username]["role"]
                messagebox.showinfo("Success", "Login Successful!")
                if role == "customer":
                    self.customer_dashboard()
                else:
                    self.admin_dashboard()
            else:
                messagebox.showerror("Error", "Invalid credentials!")

        tk.Button(self.root, text="Login", command=handle_login).pack(pady=5)
        tk.Button(self.root, text="Sign Up", command=self.show_signup_screen).pack()

    def show_signup_screen(self):
        self.clear_screen()
        tk.Label(self.root, text="Sign Up", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(self.root, text="Username").pack()
        username_entry = tk.Entry(self.root)
        username_entry.pack()

        tk.Label(self.root, text="Password").pack()
        password_entry = tk.Entry(self.root, show="*")
        password_entry.pack()

        tk.Label(self.root, text="Role (customer/admin)").pack()
        role_entry = tk.Entry(self.root)
        role_entry.pack()

        def handle_signup():
            username = username_entry.get()
            password = password_entry.get()
            role = role_entry.get().lower()

            if username in users:
                messagebox.showerror("Error", "Username already exists!")
                return
            if role not in ["customer", "admin"]:
                role = "customer"

            users[username] = {"password": password, "role": role}
            messagebox.showinfo("Success", "Account created successfully!")
            self.show_login_screen()

        tk.Button(self.root, text="Register", command=handle_signup).pack(pady=5)
        tk.Button(self.root, text="Back", command=self.show_login_screen).pack()

    #Customer Dashboard
    def customer_dashboard(self):
        self.clear_screen()
        tk.Label(self.root, text=f"Welcome, {self.current_user} (Customer)", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.root, text="View Books", width=20, command=self.view_books).pack(pady=5)
        tk.Button(self.root, text="Search Book", width=20, command=self.search_books).pack(pady=5)
        tk.Button(self.root, text="Order Books", width=20, command=self.order_books).pack(pady=5)
        tk.Button(self.root, text="Logout", width=20, command=self.show_login_screen).pack(pady=5)

    def view_books(self):
        win = tk.Toplevel(self.root)
        win.title("Available Books")

        tree = ttk.Treeview(win, columns=("ID", "Title", "Price", "Stock"), show="headings")
        tree.heading("ID", text="ID")
        tree.heading("Title", text="Title")
        tree.heading("Price", text="Price")
        tree.heading("Stock", text="Stock")

        for bid, b in books.items():
            tree.insert("", "end", values=(bid, b['title'], b['price'], b['stock']))

        tree.pack(fill="both", expand=True)

    def search_books(self):
        keyword = simpledialog.askstring("Search", "Enter book title:")
        win = tk.Toplevel(self.root)
        win.title("Search Results")

        tree = ttk.Treeview(win, columns=("ID", "Title", "Price", "Stock"), show="headings")
        for col in ("ID", "Title", "Price", "Stock"):
            tree.heading(col, text=col)

        found = False
        for bid, b in books.items():
            if keyword and keyword.lower() in b['title'].lower():
                tree.insert("", "end", values=(bid, b['title'], b['price'], b['stock']))
                found = True
        if not found:
            messagebox.showinfo("No Results", "No matching books found.")
        tree.pack(fill="both", expand=True)

    def order_books(self):
        cart = []
        win = tk.Toplevel(self.root)
        win.title("Order Books")

        tk.Label(win, text="Select Book ID to Order:").pack()
        book_id_entry = tk.Entry(win)
        book_id_entry.pack()

        tk.Label(win, text="Quantity:").pack()
        qty_entry = tk.Entry(win)
        qty_entry.pack()

        def add_to_cart():
            try:
                book_id = int(book_id_entry.get())
                qty = int(qty_entry.get())
                if book_id in books and qty <= books[book_id]["stock"]:
                    cart.append((book_id, qty))
                    messagebox.showinfo("Added", f"Added {qty} of {books[book_id]['title']}")
                else:
                    messagebox.showerror("Error", "Invalid book or stock")
            except:
                messagebox.showerror("Error", "Invalid input")

        def confirm_order():
            total = sum(books[b_id]["price"] * qty for b_id, qty in cart)
            for b_id, qty in cart:
                books[b_id]["stock"] -= qty
            orders.append({"customer": self.current_user, "items": cart, "total": total})
            messagebox.showinfo("Success", f"Order placed! Total Rs.{total}")
            win.destroy()

        tk.Button(win, text="Add to Cart", command=add_to_cart).pack(pady=5)
        tk.Button(win, text="Confirm Order", command=confirm_order).pack(pady=5)

    #Admin Dashboard
    def admin_dashboard(self):
        self.clear_screen()
        tk.Label(self.root, text=f"Welcome, {self.current_user} (Admin)", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Button(self.root, text="View Books", width=20, command=self.view_books).pack(pady=5)
        tk.Button(self.root, text="Add Product", width=20, command=self.add_product).pack(pady=5)
        tk.Button(self.root, text="Delete Product", width=20, command=self.delete_product).pack(pady=5)
        tk.Button(self.root, text="Update Product", width=20, command=self.update_product).pack(pady=5)
        tk.Button(self.root, text="View Orders", width=20, command=self.view_orders).pack(pady=5)
        tk.Button(self.root, text="Approve Orders", width=20, command=self.approve_orders).pack(pady=5)
        tk.Button(self.root, text="Logout", width=20, command=self.show_login_screen).pack(pady=5)

    def add_product(self):
        title = simpledialog.askstring("Add", "Book Title:")
        price = simpledialog.askinteger("Add", "Book Price:")
        stock = simpledialog.askinteger("Add", "Stock:")
        book_id = max(books.keys()) + 1
        books[book_id] = {"title": title, "price": price, "stock": stock}
        messagebox.showinfo("Success", "Book Added!")

    def delete_product(self):
        book_id = simpledialog.askinteger("Delete", "Enter Book ID:")
        if book_id in books:
            del books[book_id]
            messagebox.showinfo("Deleted", "Book removed")
        else:
            messagebox.showerror("Error", "Invalid ID")

    def update_product(self):
        book_id = simpledialog.askinteger("Update", "Enter Book ID:")
        if book_id in books:
            books[book_id]["title"] = simpledialog.askstring("Update", "New Title:")
            books[book_id]["price"] = simpledialog.askinteger("Update", "New Price:")
            books[book_id]["stock"] = simpledialog.askinteger("Update", "New Stock:")
            messagebox.showinfo("Updated", "Book updated successfully")
        else:
            messagebox.showerror("Error", "Invalid ID")

    def view_orders(self):
        win = tk.Toplevel(self.root)
        win.title("Orders")

        tree = ttk.Treeview(win, columns=("No", "Customer", "Total"), show="headings")
        tree.heading("No", text="No")
        tree.heading("Customer", text="Customer")
        tree.heading("Total", text="Total")

        for idx, order in enumerate(orders):
            tree.insert("", "end", values=(idx+1, order['customer'], order['total']))

        tree.pack(fill="both", expand=True)

    def approve_orders(self):
        if not orders:
            messagebox.showinfo("Info", "No orders to approve")
            return
        idx = simpledialog.askinteger("Approve", "Enter order number:")
        if 1 <= idx <= len(orders):
            approved_orders.append(orders[idx-1])
            orders.pop(idx-1)
            messagebox.showinfo("Approved", "Order Approved")
        else:
            messagebox.showerror("Error", "Invalid order number")


#Run Application
if __name__ == "__main__":
    root = tk.Tk()
    app = BookstoreApp(root)
    root.mainloop()

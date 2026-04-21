import tkinter as tk
from tkinter import messagebox
import stap as s
import deff as d

class BasePage(tk.Frame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller
        self.container = tk.Frame(self)
        self.container.pack(expand=True)

class LoginPage(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Database Login", font=("Arial", 16, "bold")).pack(pady=15)
        
        tk.Label(self.container, text="Enter Database Password:").pack(pady=5)
        self.pwd_entry = tk.Entry(self.container, show="*")
        self.pwd_entry.pack(pady=5)
        
        tk.Button(self.container, text="Connect", command=self.connect_db, width=15, bg="blue", fg="white").pack(pady=15)

    def connect_db(self):
        password = self.pwd_entry.get()
        if not password.isdigit():
            messagebox.showerror("Error", "Password must be numbers only.")
            return
            
        s.set_password(password)
        try:
            conn = s.get_connection()
            conn.close()
            messagebox.showinfo("Success", "Connected to Database!")
            self.controller.show_frame("MainMenu")
        except Exception as e:
            messagebox.showerror("Connection Failed", "Invalid Password or Database Error.\n" + str(e))

class MainMenu(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Main Menu", font=("Arial", 16, "bold")).pack(pady=15)
        
        tk.Button(self.container, text="Insert", width=20, command=lambda: controller.show_frame("InsertPage")).pack(pady=5)
        tk.Button(self.container, text="View", width=20, command=lambda: controller.show_frame("ViewPage")).pack(pady=5)
        tk.Button(self.container, text="Update", width=20, command=lambda: controller.show_frame("UpdatePage")).pack(pady=5)
        tk.Button(self.container, text="Delete", width=20, command=lambda: controller.show_frame("DeletePage")).pack(pady=5)
        tk.Button(self.container, text="Exit", width=20, bg="red", fg="white", command=controller.quit).pack(pady=15)

class InsertPage(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Insert Data", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Label(self.container, text="First Name:").pack()
        self.fn = tk.Entry(self.container)
        self.fn.pack(pady=2)
        
        tk.Label(self.container, text="Last Name:").pack()
        self.ln = tk.Entry(self.container)
        self.ln.pack(pady=2)
        
        tk.Label(self.container, text="Age:").pack()
        self.age = tk.Entry(self.container)
        self.age.pack(pady=2)
        
        tk.Button(self.container, text="Save", command=self.save, width=15).pack(pady=10)
        tk.Button(self.container, text="Back", command=lambda: controller.show_frame("MainMenu"), width=15).pack()

    def save(self):
        try:
            d.insert_data(self.fn.get(), self.ln.get(), int(self.age.get()))
            messagebox.showinfo("Success", "Data Inserted Successfully!")
            self.fn.delete(0, tk.END)
            self.ln.delete(0, tk.END)
            self.age.delete(0, tk.END)
        except Exception as e:
            messagebox.showerror("Error", str(e))

class ViewPage(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Database Records", font=("Arial", 14, "bold")).pack(pady=10)
        
        self.listbox = tk.Listbox(self.container, width=50, height=12)
        self.listbox.pack(pady=10)
        
        tk.Button(self.container, text="Load Data", command=self.load_data, width=15).pack(pady=5)
        tk.Button(self.container, text="Back", command=lambda: controller.show_frame("MainMenu"), width=15).pack()

    def load_data(self):
        self.listbox.delete(0, tk.END)
        try:
            df = d.read_all()
            if df.empty:
                self.listbox.insert(tk.END, "No data found in the table!")
            else:
                for index, row in df.iterrows():
                    self.listbox.insert(tk.END, str(row.to_dict()))
        except Exception as e:
            messagebox.showerror("Error", str(e))

class UpdatePage(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Update Data", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Label(self.container, text="ID to update:").pack()
        self.id_entry = tk.Entry(self.container)
        self.id_entry.pack(pady=2)
        
        tk.Label(self.container, text="New First Name:").pack()
        self.fn = tk.Entry(self.container)
        self.fn.pack(pady=2)
        
        tk.Label(self.container, text="New Last Name:").pack()
        self.ln = tk.Entry(self.container)
        self.ln.pack(pady=2)
        
        tk.Label(self.container, text="New Age:").pack()
        self.age = tk.Entry(self.container)
        self.age.pack(pady=2)
        
        tk.Button(self.container, text="Update", command=self.update, width=15).pack(pady=10)
        tk.Button(self.container, text="Back", command=lambda: controller.show_frame("MainMenu"), width=15).pack()

    def update(self):
        try:
            d.update_data(self.id_entry.get(), self.fn.get(), self.ln.get(), int(self.age.get()))
            messagebox.showinfo("Success", "Data Updated Successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

class DeletePage(BasePage):
    def __init__(self, master, controller):
        super().__init__(master, controller)
        tk.Label(self.container, text="Delete Data", font=("Arial", 14, "bold")).pack(pady=10)
        
        tk.Label(self.container, text="Enter ID to Delete:").pack()
        self.id_entry = tk.Entry(self.container)
        self.id_entry.pack(pady=10)
        
        tk.Button(self.container, text="Delete", command=self.delete, width=15, bg="red", fg="white").pack(pady=5)
        tk.Button(self.container, text="Back", command=lambda: controller.show_frame("MainMenu"), width=15).pack()

    def delete(self):
        try:
            d.delete_data(self.id_entry.get())
            messagebox.showinfo("Success", "Data Deleted Successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

class DatabaseApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Database System")
        self.geometry("500x500") 
        
        self.main_container = tk.Frame(self)
        self.main_container.pack(fill="both", expand=True)
        
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        for F in (LoginPage, MainMenu, InsertPage, ViewPage, UpdatePage, DeletePage):
            page_name = F.__name__
            frame = F(master=self.main_container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
            
        self.show_frame("LoginPage")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

if __name__ == "__main__":
    app = DatabaseApp()
    app.mainloop()
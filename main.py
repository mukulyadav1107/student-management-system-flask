import customtkinter as ctk
from tkinter import messagebox
import random
import string
import pyperclip

from database import (
    register_user,
    login_user,
    add_password,
    get_passwords,
    delete_password,
    get_user_id
)

from encryption import encrypt_password, decrypt_password

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class PasswordManager(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Secure Password Manager")
        self.geometry("900x600")

        self.current_user = None
        self.user_id = None

        self.show_login()

    # ---------------- LOGIN ----------------

    def clear_window(self):
        for widget in self.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_window()

        title = ctk.CTkLabel(
            self,
            text="Password Manager",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=30)

        self.login_user_entry = ctk.CTkEntry(
            self,
            placeholder_text="Username",
            width=300
        )
        self.login_user_entry.pack(pady=10)

        self.login_pass_entry = ctk.CTkEntry(
            self,
            placeholder_text="Password",
            show="*",
            width=300
        )
        self.login_pass_entry.pack(pady=10)

        login_btn = ctk.CTkButton(
            self,
            text="Login",
            command=self.login
        )
        login_btn.pack(pady=10)

        register_btn = ctk.CTkButton(
            self,
            text="Register",
            command=self.show_register
        )
        register_btn.pack(pady=10)

    def login(self):
        username = self.login_user_entry.get()
        password = self.login_pass_entry.get()

        user = login_user(username, password)

        if user:
            self.current_user = username
            self.user_id = get_user_id(username)
            self.show_dashboard()

        else:
            messagebox.showerror(
                "Error",
                "Invalid username or password"
            )

    # ---------------- REGISTER ----------------

    def show_register(self):
        self.clear_window()

        title = ctk.CTkLabel(
            self,
            text="Create Account",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=30)

        self.reg_user = ctk.CTkEntry(
            self,
            placeholder_text="Username",
            width=300
        )
        self.reg_user.pack(pady=10)

        self.reg_pass = ctk.CTkEntry(
            self,
            placeholder_text="Password",
            show="*",
            width=300
        )
        self.reg_pass.pack(pady=10)

        create_btn = ctk.CTkButton(
            self,
            text="Create Account",
            command=self.register
        )
        create_btn.pack(pady=10)

        back_btn = ctk.CTkButton(
            self,
            text="Back",
            command=self.show_login
        )
        back_btn.pack(pady=10)

    def register(self):
        username = self.reg_user.get()
        password = self.reg_pass.get()

        if register_user(username, password):
            messagebox.showinfo(
                "Success",
                "Account created successfully"
            )
            self.show_login()

        else:
            messagebox.showerror(
                "Error",
                "Username already exists"
            )

    # ---------------- DASHBOARD ----------------

    def show_dashboard(self):
        self.clear_window()

        top_frame = ctk.CTkFrame(self)
        top_frame.pack(fill="x", padx=10, pady=10)

        welcome = ctk.CTkLabel(
            top_frame,
            text=f"Welcome, {self.current_user}",
            font=("Arial", 22, "bold")
        )
        welcome.pack(side="left", padx=10)

        logout_btn = ctk.CTkButton(
            top_frame,
            text="Logout",
            command=self.show_login
        )
        logout_btn.pack(side="right", padx=10)

        self.website_entry = ctk.CTkEntry(
            self,
            placeholder_text="Website",
            width=300
        )
        self.website_entry.pack(pady=5)

        self.email_entry = ctk.CTkEntry(
            self,
            placeholder_text="Email",
            width=300
        )
        self.email_entry.pack(pady=5)

        self.password_entry = ctk.CTkEntry(
            self,
            placeholder_text="Password",
            width=300
        )
        self.password_entry.pack(pady=5)

        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=10)

        add_btn = ctk.CTkButton(
            btn_frame,
            text="Save Password",
            command=self.save_password
        )
        add_btn.grid(row=0, column=0, padx=5)

        gen_btn = ctk.CTkButton(
            btn_frame,
            text="Generate Password",
            command=self.generate_password
        )
        gen_btn.grid(row=0, column=1, padx=5)

        copy_btn = ctk.CTkButton(
            btn_frame,
            text="Copy Password",
            command=self.copy_password
        )
        copy_btn.grid(row=0, column=2, padx=5)

        refresh_btn = ctk.CTkButton(
            btn_frame,
            text="Refresh",
            command=self.load_passwords
        )
        refresh_btn.grid(row=0, column=3, padx=5)

        self.delete_id_entry = ctk.CTkEntry(
            self,
            placeholder_text="Enter ID to Delete",
            width=200
        )
        self.delete_id_entry.pack(pady=5)

        delete_btn = ctk.CTkButton(
            self,
            text="Delete Password",
            command=self.delete_selected_password
        )
        delete_btn.pack(pady=5)
        self.password_box = ctk.CTkTextbox(
            self,
            width=800,
            height=250
        )
        self.password_box.pack(pady=15)

        self.load_passwords()

    # ---------------- FUNCTIONS ----------------

    def save_password(self):

        website = self.website_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()

        encrypted = encrypt_password(password)

        add_password(
            self.user_id,
            website,
            email,
            encrypted
        )

        messagebox.showinfo(
            "Success",
            "Password Saved"
        )

        self.load_passwords()

    def generate_password(self):

        chars = (
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        )

        password = "".join(
            random.choice(chars)
            for _ in range(12)
        )

        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)

    def copy_password(self):
        pyperclip.copy(
            self.password_entry.get()
        )

        messagebox.showinfo(
            "Copied",
            "Password copied to clipboard"
        )

    def load_passwords(self):

        self.password_box.delete("1.0", "end")

        data = get_passwords(self.user_id)

        for row in data:

            record_id = row[0]
            website = row[2]
            email = row[3]

            try:
                password = decrypt_password(row[4])
            except:
                password = "ERROR"

            self.password_box.insert(
                "end",
                f"ID: {record_id}\n"
                f"Website: {website}\n"
                f"Email: {email}\n"
                f"Password: {password}\n"
                f"{'-'*40}\n"
            )
            
    def delete_selected_password(self):

        try:
            record_id = int(
                self.delete_id_entry.get()
            )

            delete_password(record_id)

            messagebox.showinfo(
                "Success",
                "Password Deleted"
            )

            self.load_passwords()

        except:
            messagebox.showerror(
                "Error",
                "Invalid ID"
            )

app = PasswordManager()
app.mainloop()
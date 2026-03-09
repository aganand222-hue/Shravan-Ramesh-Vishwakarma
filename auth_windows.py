import customtkinter as ctk
import sqlite3
from tkinter import messagebox
from config import DB_NAME

class RegisterWindow(ctk.CTkToplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Register New User")
        self.geometry("350x300")
        self.attributes("-topmost", True)

        ctk.CTkLabel(self, text="Create New User Account", font=("Arial", 16, "bold")).pack(pady=20)
        self.u_in = ctk.CTkEntry(self, placeholder_text="Username", width=200); self.u_in.pack(pady=10)
        self.p_in = ctk.CTkEntry(self, placeholder_text="Password", show="*", width=200); self.p_in.pack(pady=10)
        ctk.CTkButton(self, text="Register", command=self.save, fg_color="#27ae60").pack(pady=20)

    def save(self):
        un, pw = self.u_in.get().strip(), self.p_in.get().strip()
        if un and pw:
            try:
                conn = sqlite3.connect(DB_NAME)
                conn.execute("INSERT INTO users (username, password, role) VALUES (?, ?, 'user')", (un, pw))
                conn.commit(); conn.close()
                messagebox.showinfo("Success", "User Registered"); self.destroy()
            except: messagebox.showerror("Error", "User already exists")

class PasswordWindow(ctk.CTkToplevel):
    def __init__(self, master, current_user):
        super().__init__(master)
        self.current_user = current_user
        self.geometry("300x200"); self.attributes("-topmost", True)
        self.p1 = ctk.CTkEntry(self, placeholder_text="New Password", show="*"); self.p1.pack(pady=20)
        ctk.CTkButton(self, text="Update", command=self.update_pw).pack()

    def update_pw(self):
        conn = sqlite3.connect(DB_NAME)
        conn.execute("UPDATE users SET password=? WHERE username=?", (self.p1.get(), self.current_user))
        conn.commit(); conn.close()
        messagebox.showinfo("Success", "Updated"); self.destroy()
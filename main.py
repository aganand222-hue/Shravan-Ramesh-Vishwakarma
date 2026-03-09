import customtkinter as ctk
import sqlite3
from tkinter import ttk, messagebox
from datetime import datetime

from config import *
from database import setup_database
from calculator import ScrollingCalculator
from auth_windows import RegisterWindow, PasswordWindow
import logic

class ShravanApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Shravan Enterprises - Management System")
        self.geometry(WINDOW_SIZE)
        ctk.set_appearance_mode(APPEARANCE_MODE)
        ctk.set_default_color_theme(COLOR_THEME)
        self.current_user = None
        self.show_login()

    def clear_window(self):
        for widget in self.winfo_children(): widget.destroy()

    def show_login(self):
        self.clear_window()
        self.geometry("400x500")
        frame = ctk.CTkFrame(self)
        frame.pack(expand=True, fill="both", padx=20, pady=20)
        ctk.CTkLabel(frame, text="Shravan Enterprises", font=("Arial", 24, "bold")).pack(pady=30)
        u_entry = ctk.CTkEntry(frame, placeholder_text="Username", width=250); u_entry.pack(pady=10)
        p_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=250); p_entry.pack(pady=10)

        def attempt_login():
            conn = sqlite3.connect(DB_NAME); cur = conn.cursor()
            cur.execute("SELECT role FROM users WHERE username=? AND password=?", (u_entry.get().strip(), p_entry.get().strip()))
            if cur.fetchone():
                self.current_user = u_entry.get().strip()
                self.show_dashboard()
            else: messagebox.showerror("Error", "Invalid Login")
            conn.close()

        ctk.CTkButton(frame, text="Login", command=attempt_login).pack(pady=30)

    def show_dashboard(self):
        self.clear_window()
        self.geometry(WINDOW_SIZE)
        self.grid_columnconfigure(0, weight=1); self.grid_columnconfigure(1, weight=4); self.grid_rowconfigure(1, weight=1)

        # Summary Header
        summary = ctk.CTkFrame(self, height=100); summary.grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        self.rev_lbl = ctk.CTkLabel(summary, text="Total Revenue: 0", font=("Arial", 18, "bold"), text_color="#1f6aa5"); self.rev_lbl.pack(side="left", padx=30)
        self.exp_lbl = ctk.CTkLabel(summary, text="Total Expense: 0", font=("Arial", 18, "bold"), text_color="#e74c3c"); self.exp_lbl.pack(side="left", padx=30)
        self.pro_lbl = ctk.CTkLabel(summary, text="Total Profit: 0", font=("Arial", 18, "bold"), text_color="#2ecc71"); self.pro_lbl.pack(side="left", padx=30)

        ctk.CTkButton(summary, text="Logout", fg_color="#c0392b", width=80, command=self.show_login).pack(side="right", padx=10)
        ctk.CTkButton(summary, text="Calculator", fg_color="#8e44ad", command=lambda: ScrollingCalculator(self)).pack(side="right", padx=5)
        ctk.CTkButton(summary, text="Add New User", fg_color="#27ae60", command=lambda: RegisterWindow(self)).pack(side="right", padx=5)
        ctk.CTkButton(summary, text="Update Passward", command=lambda: PasswordWindow(self, self.current_user)).pack(side="right", padx=5)

        # Form
        form = ctk.CTkFrame(self, width=300); form.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        labels = ["Site Name", "Fabrication", "Advance", "Material", "Travel", "Food/Day", "Accomm/Day", "Workers", "Salary/Day", "Days"]
        self.entries = []
        for i, text in enumerate(labels):
            ctk.CTkLabel(form, text=text).grid(row=i, column=0, pady=5, padx=10, sticky="w")
            e = ctk.CTkEntry(form, width=180); e.grid(row=i, column=1, pady=5, padx=10); self.entries.append(e)
        ctk.CTkButton(form, text="Refresh Data", command=self.refresh_action).grid(row=11, column=0, columnspan=2, pady=15)

        # Table
        table_frame = ctk.CTkFrame(self); table_frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
        table_frame.grid_rowconfigure(0, weight=1); table_frame.grid_columnconfigure(0, weight=1)
        style = ttk.Style(); style.theme_use("default")
        style.configure("Treeview", background="#2b2b2b", foreground="white", fieldbackground="#2b2b2b", rowheight=30)
        cols = ("ID", "Date", "Site", "Fab", "Adv", "Mat", "Trv", "Food", "Acc", "Work", "Sal", "Days", "Total Exp", "Profit")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")
        for col in cols: self.tree.heading(col, text=col); self.tree.column(col, width=100, anchor="center")
        self.tree.grid(row=0, column=0, sticky="nsew"); self.tree.bind("<ButtonRelease-1>", self.select_record)

        # Actions
        action_frame = ctk.CTkFrame(self); action_frame.grid(row=2, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        self.search_entry = ctk.CTkEntry(action_frame, placeholder_text="Search...", width=300); self.search_entry.pack(side="left", padx=10)
        ctk.CTkButton(action_frame, text="Search", command=self.load_data).pack(side="left", padx=5)
        ctk.CTkButton(action_frame, text="Add Project", command=self.add_project).pack(side="left", padx=5)
        ctk.CTkButton(action_frame, text="Update", fg_color="orange", command=self.update_project).pack(side="left", padx=5)
        ctk.CTkButton(action_frame, text="Delete Selected", fg_color="#c0392b", command=self.delete_project).pack(side="right", padx=10)
        self.load_data()

    def refresh_action(self):
        for e in self.entries: e.delete(0, 'end')
        self.load_data()

    def load_data(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        rows = logic.get_all_projects(self.search_entry.get())
        rt=et=pt=0
        for r in rows:
            self.tree.insert("", "end", values=r)
            rt+=r[3]; et+=r[12]; pt+=r[13]
        self.rev_lbl.configure(text=f"Total Revenue: {rt:,.0f}")
        self.exp_lbl.configure(text=f"Total Expense: {et:,.0f}")
        self.pro_lbl.configure(text=f"Total Profit: {pt:,.0f}")

    def add_project(self):
        exp, prof = logic.calculate_metrics(self.entries)
        if exp is None: return
        d = [e.get() for e in self.entries]
        dt = datetime.now().strftime("%Y-%m-%d %H:%M")
        conn = sqlite3.connect(DB_NAME)
        conn.execute("INSERT INTO projects (date_time, site_name, fabrication, advance, material, travel, food, accommodation, workers, salary, days, total_expense, profit) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                     (dt, d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7], d[8], d[9], exp, prof))
        conn.commit(); conn.close(); self.load_data()

    def update_project(self):
        sel = self.tree.selection()
        if not sel: return
        exp, prof = logic.calculate_metrics(self.entries)
        rid = self.tree.item(sel[0])["values"][0]
        d = [e.get() for e in self.entries]
        conn = sqlite3.connect(DB_NAME)
        conn.execute("UPDATE projects SET site_name=?, fabrication=?, advance=?, material=?, travel=?, food=?, accommodation=?, workers=?, salary=?, days=?, total_expense=?, profit=? WHERE id=?",
                     (d[0], d[1], d[2], d[3], d[4], d[5], d[6], d[7], d[8], d[9], exp, prof, rid))
        conn.commit(); conn.close(); self.load_data()

    def delete_project(self):
        sel = self.tree.selection()
        if sel and messagebox.askyesno("Confirm", "Delete?"):
            rid = self.tree.item(sel[0])["values"][0]
            conn = sqlite3.connect(DB_NAME); conn.execute("DELETE FROM projects WHERE id=?", (rid,)); conn.commit(); conn.close(); self.load_data()

    def select_record(self, event):
        sel = self.tree.selection()
        if sel:
            v = self.tree.item(sel[0])["values"]
            for i in range(10): 
                self.entries[i].delete(0,'end'); self.entries[i].insert(0, v[i+2])

if __name__ == "__main__":
    setup_database()
    app = ShravanApp()
    app.mainloop()

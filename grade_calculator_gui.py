import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

HISTORY_FILE = "history.json"

def calculate_average(marks):
    if not marks:
        return 0.0
    return sum(marks) / len(marks)

def assign_grade(average):
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

def load_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except:
            return []
    return []

def save_history(record):
    history = load_history()
    history.append(record)
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=4)

class GradeCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grade Calculator Pro")
        self.root.geometry("500x650")
        
        self.colors = {
            "bg": "#2b2b2b",
            "fg": "#ffffff",
            "card": "#333333",
            "input_bg": "#404040",
            "primary": "#007acc",
            "primary_hover": "#005fa3",
            "danger": "#d9534f",
            "danger_hover": "#c9302c"
        }
        
        self.root.configure(bg=self.colors["bg"])
        self.setup_styles()
        
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill='both', expand=True)

        title_label = ttk.Label(main_frame, text="Grade Calculator", style="Title.TLabel")
        title_label.pack(pady=(0, 15))

        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(expand=True, fill='both')
        
        self.calc_frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(self.calc_frame, text='  CALCULATOR  ')
        
        self.history_frame = ttk.Frame(self.notebook, style="Card.TFrame")
        self.notebook.add(self.history_frame, text='  HISTORY  ')
        
        self.setup_calculator_tab()
        self.setup_history_tab()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.style.configure(".", 
            background=self.colors["bg"], 
            foreground=self.colors["fg"], 
            font=("Segoe UI", 10)
        )
        self.style.configure("TFrame", background=self.colors["bg"])
        
        self.style.configure("Card.TFrame", background=self.colors["card"])
        
        self.style.configure("TNotebook", background=self.colors["bg"], borderwidth=0)
        self.style.configure("TNotebook.Tab", 
            padding=[15, 10], 
            font=("Segoe UI", 10, "bold"),
            background=self.colors["bg"],
            foreground=self.colors["fg"],
            borderwidth=0
        )
        self.style.map("TNotebook.Tab", 
            background=[("selected", self.colors["card"])], 
            foreground=[("selected", self.colors["primary"])]
        )

        self.style.configure("TLabel", background=self.colors["card"], foreground=self.colors["fg"])
        self.style.configure("Title.TLabel", 
            font=("Segoe UI", 24, "bold"), 
            background=self.colors["bg"], 
            foreground=self.colors["primary"]
        )
        self.style.configure("Result.TLabel", 
            font=("Segoe UI", 16, "bold"), 
            foreground=self.colors["primary"], 
            background=self.colors["card"]
        )

        self.style.configure("TEntry", 
            fieldbackground=self.colors["input_bg"],
            foreground=self.colors["fg"],
            padding=8,
            borderwidth=0
        )
        
        self.style.configure("TButton", 
            font=("Segoe UI", 10, "bold"), 
            padding=10, 
            borderwidth=0,
            background=self.colors["primary"],
            foreground="white"
        )
        self.style.map("TButton",
            background=[('active', self.colors["primary_hover"]), ('!disabled', self.colors["primary"])],
            foreground=[('!disabled', 'white')]
        )
        
        self.style.configure("Clear.TButton", background=self.colors["danger"])
        self.style.map("Clear.TButton",
            background=[('active', self.colors["danger_hover"]), ('!disabled', self.colors["danger"])],
            foreground=[('!disabled', 'white')]
        )

        self.style.configure("Treeview", 
            background=self.colors["input_bg"],
            foreground=self.colors["fg"],
            rowheight=30,
            fieldbackground=self.colors["input_bg"],
            font=("Segoe UI", 10),
            borderwidth=0
        )
        self.style.configure("Treeview.Heading", 
            font=("Segoe UI", 10, "bold"), 
            background=self.colors["bg"],
            foreground=self.colors["fg"],
            borderwidth=0
        )
        self.style.map("Treeview", background=[('selected', self.colors["primary"])])

    def setup_calculator_tab(self):
        container = ttk.Frame(self.calc_frame, padding="30", style="Card.TFrame")
        container.pack(fill='both', expand=True)
        
        ttk.Label(container, text="STUDENT NAME", font=("Segoe UI", 9, "bold"), foreground="#888888").pack(anchor='w', pady=(0, 5))
        self.name_entry = ttk.Entry(container, font=("Segoe UI", 11))
        self.name_entry.pack(fill='x', pady=(0, 15))
        
        self.subjects = ["Math", "Science", "English", "History", "Computer Science"]
        self.entries = {}
        
        for subject in self.subjects:
            frame = ttk.Frame(container, style="Card.TFrame")
            frame.pack(fill='x', pady=5)
            
            ttk.Label(frame, text=subject, width=20, font=("Segoe UI", 11)).pack(side='left')
            entry = ttk.Entry(frame, font=("Segoe UI", 11))
            entry.pack(side='right', expand=True, fill='x')
            self.entries[subject] = entry
            
        btn_frame = ttk.Frame(container, style="Card.TFrame")
        btn_frame.pack(pady=30, fill='x')
        
        calc_btn = ttk.Button(btn_frame, text="CALCULATE & SAVE", command=self.on_calculate)
        calc_btn.pack(side='left', expand=True, fill='x', padx=(0, 10))
        
        clear_btn = ttk.Button(btn_frame, text="CLEAR", command=self.clear_inputs, style="Clear.TButton")
        clear_btn.pack(side='right', expand=True, fill='x', padx=(10, 0))
        
        self.result_var = tk.StringVar(value="Average: --   |   Grade: --")
        result_label = ttk.Label(container, textvariable=self.result_var, style="Result.TLabel", anchor="center")
        result_label.pack(pady=10, fill='x')

    def setup_history_tab(self):
        container = ttk.Frame(self.history_frame, padding="15", style="Card.TFrame")
        container.pack(fill='both', expand=True)

        columns = ("name", "average", "grade")
        self.tree = ttk.Treeview(container, columns=columns, show='headings', selectmode='browse')
        
        self.tree.heading("name", text="NAME")
        self.tree.heading("average", text="AVERAGE")
        self.tree.heading("grade", text="GRADE")
        
        self.tree.column("name", width=200)
        self.tree.column("average", width=100, anchor='center')
        self.tree.column("grade", width=80, anchor='center')
        
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', expand=True, fill='both')
        scrollbar.pack(side='right', fill='y')
        
        btn_frame = ttk.Frame(self.history_frame, padding="15", style="Card.TFrame")
        btn_frame.pack(fill='x')
        refresh_btn = ttk.Button(btn_frame, text="REFRESH HISTORY", command=self.refresh_history)
        refresh_btn.pack(fill='x')
        
        self.refresh_history()

    def on_calculate(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Input Error", "Please enter the student's name.")
            return

        marks = []
        try:
            for subject in self.subjects:
                val_str = self.entries[subject].get()
                if not val_str:
                     messagebox.showerror("Input Error", f"Please enter marks for {subject}.")
                     return
                
                val = float(val_str)
                if val < 0 or val > 100:
                    messagebox.showerror("Input Error", f"Marks for {subject} must be between 0 and 100.")
                    return
                marks.append(val)
            
            average = calculate_average(marks)
            grade = assign_grade(average)
            
            self.result_var.set(f"Average: {average:.2f}   |   Grade: {grade}")
            
            record = {"name": name, "average": round(average, 2), "grade": grade}
            save_history(record)
            self.refresh_history()
            
            messagebox.showinfo("Success", "Results calculated and saved!")
            
        except ValueError:
            messagebox.showerror("Input Error", "Please enter valid numeric marks.")

    def clear_inputs(self):
        self.name_entry.delete(0, tk.END)
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        self.result_var.set("Average: --   |   Grade: --")

    def refresh_history(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        history = load_history()
        for record in reversed(history):
            self.tree.insert("", tk.END, values=(record.get("name"), record.get("average"), record.get("grade")))

if __name__ == "__main__":
    root = tk.Tk()
    app = GradeCalculatorApp(root)
    root.mainloop()

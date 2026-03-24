import pandas as pd
import tkinter as tk
from tkinter import messagebox, ttk 

file_name = "expenses.csv"

def save_data():
    date = entry_date.get()
    category = combo_category.get() 
    amount = entry_amount.get()
    note = entry_note.get()

    if not date or not amount:
        messagebox.showwarning("Warning", "Please enter the date and amount!")
        return

    try:
        amount_val = float(amount)
        new_data = {"Date": [date], "Category": [category], "Amount": [amount_val], "Note": [note]}
        df_new = pd.DataFrame(new_data)

        try:
            df_old = pd.read_csv(file_name)
            df = pd.concat([df_old, df_new], ignore_index=True)
        except FileNotFoundError:
            df = df_new
        
        df.to_csv(file_name, index=False)
        messagebox.showinfo("Successful", "Data saved! ")
        
        entry_amount.delete(0, tk.END)
        entry_note.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Incorrect", "Enter only a number for the amount!")

# --- UI Setup ---
root = tk.Tk()
root.title("Expense Master v1.0")
root.geometry("400x450")
root.configure(bg="#f0f0f0") # Background Color

# Heading
label_title = tk.Label(root, text="Expense Tracker", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
label_title.pack(pady=20)

# Input Fields
tk.Label(root, text="Date (YYYY-MM-DD):", bg="#f0f0f0").pack()
entry_date = tk.Entry(root, font=("Arial", 12))
entry_date.insert(0, "2024-05-20") # Default date
entry_date.pack(pady=5)

tk.Label(root, text="Type (Category):", bg="#f0f0f0").pack()
combo_category = ttk.Combobox(root, values=["Food", "Travel", "Bills", "Rent", "Other"], font=("Arial", 12))
combo_category.current(0)
combo_category.pack(pady=5)

tk.Label(root, text="Amount (Amount):", bg="#f0f0f0").pack()
entry_amount = tk.Entry(root, font=("Arial", 12))
entry_amount.pack(pady=5)

tk.Label(root, text="Note (Note):", bg="#f0f0f0").pack()
entry_note = tk.Entry(root, font=("Arial", 12))
entry_note.pack(pady=5)

# Save Button
btn_save = tk.Button(root, text="SAVE EXPENSE", command=save_data, bg="#27ae60", fg="white", font=("Arial", 12, "bold"), width=20)
btn_save.pack(pady=25)

root.mainloop()
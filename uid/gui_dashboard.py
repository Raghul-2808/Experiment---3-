import tkinter as tk
from tkinter import messagebox, simpledialog
import os


def update_status(msg, color="black"):
    lbl_status.config(text=msg, fg=color)


def create_action():
    filename = simpledialog.askstring("Create", "Enter name for new file:")
    if filename:
        if not filename.endswith(".txt"): filename += ".txt"
        with open(filename, "w") as f:
            f.write("Created via GUI")
        update_status(f"Created: {filename}", "green")
        messagebox.showinfo("Success", f"{filename} created!")


def rename_action():
    old_name = simpledialog.askstring("Rename", "Enter CURRENT filename:")
    if not old_name: return
    if not old_name.endswith(".txt"): old_name += ".txt"

    if not os.path.exists(old_name):
        messagebox.showerror("Error", "File not found!")
        return

    new_name = simpledialog.askstring("Rename", "Enter NEW filename:")
    if not new_name: return
    if not new_name.endswith(".txt"): new_name += ".txt"

    try:
        os.rename(old_name, new_name)
        update_status(f"Renamed to: {new_name}", "blue")
        messagebox.showinfo("Success", "File renamed.")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def delete_action():
    filename = simpledialog.askstring("Delete", "Enter filename to DELETE:")
    if not filename: return
    if not filename.endswith(".txt"): filename += ".txt"

    if os.path.exists(filename):
        confirm = messagebox.askyesno("Confirm", f"Are you sure you want to delete {filename}?")
        if confirm:
            os.remove(filename)
            update_status(f"Deleted: {filename}", "red")
    else:
        messagebox.showerror("Error", "File not found")


# UI Setup
root = tk.Tk()
root.title("GUI File Manager")
root.geometry("300x350")

tk.Label(root, text="FILE CONTROL CENTER", font=("Helvetica", 12, "bold")).pack(pady=20)

btn_create = tk.Button(root, text="➕ Create File", bg="#90ee90", width=20, command=create_action)
btn_create.pack(pady=10)

btn_rename = tk.Button(root, text="✏️ Rename File", bg="#add8e6", width=20, command=rename_action)
btn_rename.pack(pady=10)

btn_delete = tk.Button(root, text="🗑️ Delete File", bg="#ffcccb", width=20, command=delete_action)
btn_delete.pack(pady=10)

lbl_status = tk.Label(root, text="Ready", pady=20)
lbl_status.pack()

root.mainloop()
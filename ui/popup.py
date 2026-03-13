import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime, timedelta
import os

from models.deletion_model import add_deletion_task


def schedule_popup(file_path, category):
    root = tk.Tk()
    root.withdraw()

    file_name = os.path.basename(file_path)

    # Step 1: Ask user with AI suggestion
    confirm = messagebox.askyesno(
        "FileAuraAI Detection",
        f"New file downloaded:\n\n{file_name}\n\n"
        f"AI Suggested Category: {category}\n\n"
        f"Do you want to schedule deletion?"
    )

    if not confirm:
        root.destroy()
        return

    # Step 2: Ask deletion time
    minutes = simpledialog.askinteger(
        "Deletion Schedule",
        "Enter deletion time in minutes (e.g., 1, 2, 5):",
        minvalue=1,
        maxvalue=1440
    )

    if minutes is None:
        messagebox.showinfo(
            "Cancelled",
            "Deletion scheduling cancelled"
        )
        root.destroy()
        return

    # Step 3: Calculate deletion time
    delete_at = datetime.now() + timedelta(minutes=minutes)

    # Step 4: Save to DB queue
    add_deletion_task(file_path, delete_at.isoformat())

    # Step 5: Confirmation popup
    messagebox.showinfo(
        "Deletion Scheduled",
        f"File: {file_name}\n\n"
        f"AI Category: {category}\n\n"
        f"Deletion scheduled at:\n{delete_at}"
    )

    root.destroy()


def show_queue_popup(tasks):

    if not tasks:
        return

    root = tk.Tk()
    root.withdraw()

    msg = "Files currently in deletion queue:\n\n"

    for t in tasks:
        msg += f"- {os.path.basename(t[1])}\n"
        msg += f"  Delete at: {t[2]}\n\n"

    messagebox.showinfo("Deletion Queue", msg)

    root.destroy()
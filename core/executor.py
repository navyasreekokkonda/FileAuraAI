import os
import time
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import simpledialog, messagebox

from models.deletion_model import (
    get_due_tasks,
    mark_deleted,
    reschedule_task
)


def show_due_popup(task_id, file_path, delete_at):
    root = tk.Tk()
    root.withdraw()

    msg = (
        "⏰ File Deletion Reminder\n\n"
        f"📄 File: {os.path.basename(file_path)}\n"
        f"🕒 Scheduled at: {delete_at}\n\n"
        "Do you want to proceed with deletion?\n\n"
        "YES → Delete now\n"
        "NO  → Keep & reschedule"
    )

    proceed = messagebox.askyesno("FileAuraAI – Deletion Due", msg)

    if proceed:
        if os.path.exists(file_path):
            os.remove(file_path)
        mark_deleted(task_id)

        messagebox.showinfo(
            "Deleted",
            "File deleted successfully."
        )
    else:
        choice = simpledialog.askstring(
            "Reschedule Deletion",
            "Reschedule for:\n"
            "1 = 10 minutes\n"
            "2 = 1 day\n"
            "3 = 7 days\n\n"
            "Enter choice (1–3):"
        )

        if choice == "1":
            new_time = datetime.now() + timedelta(minutes=10)
        elif choice == "2":
            new_time = datetime.now() + timedelta(days=1)
        elif choice == "3":
            new_time = datetime.now() + timedelta(days=7)
        else:
            root.destroy()
            return

        reschedule_task(task_id, new_time)

        messagebox.showinfo(
            "Rescheduled",
            f"New deletion time:\n{new_time.strftime('%Y-%m-%d %H:%M:%S')}"
        )

    root.destroy()


def start_executor():
    while True:
        due_tasks = get_due_tasks()

        for task_id, file_path, delete_at in due_tasks:
            show_due_popup(task_id, file_path, delete_at)

        time.sleep(30)  # check every 30 seconds

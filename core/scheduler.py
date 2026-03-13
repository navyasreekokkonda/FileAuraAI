import time
import os
from datetime import datetime
from tkinter import Tk, messagebox

from models.deletion_model import get_due_tasks, mark_deleted


# =========================================
# POPUP ON APP START (RECOVER QUEUE)
# =========================================
def show_queued_due_popup():
    tasks = get_due_tasks()

    if not tasks:
        return  # nothing pending

    root = Tk()
    root.withdraw()

    msg = "The following files were already scheduled\nand are due for deletion:\n\n"

    for task in tasks:
        _, file_path, delete_at = task
        msg += f"- {os.path.basename(file_path)}\n"

    msg += "\nDo you want to delete them now?"

    proceed = messagebox.askyesno(
        "Pending Deletions Found",
        msg
    )

    if proceed:
        for task in tasks:
            task_id, file_path, _ = task
            if os.path.exists(file_path):
                try:
                    os.remove(file_path)
                except Exception:
                    pass
            mark_deleted(task_id)

        messagebox.showinfo(
            "Deletion Completed",
            "Queued files were deleted successfully."
        )

    root.destroy()


# =========================================
# CONTINUOUS SCHEDULER (WHILE APP IS RUNNING)
# =========================================
def start_scheduler():
    while True:
        tasks = get_due_tasks()

        for task in tasks:
            task_id, file_path, delete_at = task

            root = Tk()
            root.withdraw()

            file_name = os.path.basename(file_path)

            proceed = messagebox.askyesno(
                "Deletion Due",
                f"File scheduled for deletion:\n\n{file_name}\n\n"
                f"Delete now?"
            )

            root.destroy()

            if proceed:
                if os.path.exists(file_path):
                    try:
                        os.remove(file_path)
                    except Exception:
                        pass

                mark_deleted(task_id)

        time.sleep(10)  # check every 10 seconds
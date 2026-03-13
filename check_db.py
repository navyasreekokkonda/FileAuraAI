from models.deletion_model import get_queued_tasks
import os
from datetime import datetime

def main():
    tasks = get_queued_tasks()

    if not tasks:
        print("✅ No files currently in deletion queue")
        return

    print("\n📦 FILES CURRENTLY IN DELETION QUEUE:\n")

    for task in tasks:
        task_id, file_path, delete_at = task
        file_name = os.path.basename(file_path)

        delete_time = datetime.fromisoformat(delete_at)
        overdue = "YES" if delete_time < datetime.now() else "NO"

        print(f"🆔 Task ID : {task_id}")
        print(f"📄 File    : {file_name}")
        print(f"📁 Path    : {file_path}")
        print(f"⏰ Delete  : {delete_time}")
        print(f"⌛ Overdue : {overdue}")
        print(f"📌 Status  : QUEUED")
        print("-" * 50)

if __name__ == "__main__":
    main()
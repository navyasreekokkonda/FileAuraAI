import os
import time
from models.deletion_model import mark_completed

def delete_worker(delete_queue):
    print("🧹 Deletion worker started")

    while True:
        if delete_queue.empty():
            time.sleep(2)
            continue

        task_id, file_path = delete_queue.get()

        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"🗑️ Deleted: {file_path}")
            else:
                print(f"⚠️ File not found: {file_path}")

            mark_completed(task_id)

        except Exception as e:
            print(f"❌ Error deleting {file_path}: {e}")

        delete_queue.task_done()

import time
from datetime import datetime

from models.deletion_model import get_due_tasks
from ui.popup import deletion_due_popup


def start_deletion_executor():
    while True:
        now = datetime.now().isoformat()
        tasks = get_due_tasks(now)

        for task_id, file_path, _ in tasks:
            deletion_due_popup(task_id, file_path)

        time.sleep(10)

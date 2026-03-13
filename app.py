import threading
import time

from core.download_watcher import start_download_watcher
from core.scheduler import start_scheduler, show_queued_due_popup


def main():
    print("🚀 FileAuraAI started successfully")
    print("👀 Monitoring Downloads folder...")

    # 🔔 VERY IMPORTANT: recover queued deletions
    show_queued_due_popup()

    watcher_thread = threading.Thread(
        target=start_download_watcher,
        daemon=True
    )

    scheduler_thread = threading.Thread(
        target=start_scheduler,
        daemon=True
    )

    watcher_thread.start()
    scheduler_thread.start()

    # keep app alive
    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()
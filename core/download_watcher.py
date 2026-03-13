import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from ui.popup import schedule_popup
from ai.classifier import classify_file   # AI classifier

DOWNLOADS_PATH = os.path.join(os.path.expanduser("~"), "Downloads")


class DownloadHandler(FileSystemEventHandler):

    def on_created(self, event):

        if event.is_directory:
            return

        file_path = event.src_path

        # ignore temporary download files
        if file_path.endswith((".tmp", ".crdownload", ".part")):
            return

        time.sleep(2)  # allow download to finish

        try:
            # AI classification
            category = classify_file(file_path)
        except Exception as e:
            print("AI classification failed:", e)
            category = "others"

        # Send both file and category to popup
        schedule_popup(file_path, category)


def start_download_watcher():

    if not os.path.exists(DOWNLOADS_PATH):
        print("Downloads folder not found")
        return

    print("FileAuraAI watching:", DOWNLOADS_PATH)

    event_handler = DownloadHandler()
    observer = Observer()

    observer.schedule(event_handler, DOWNLOADS_PATH, recursive=False)
    observer.start()

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()
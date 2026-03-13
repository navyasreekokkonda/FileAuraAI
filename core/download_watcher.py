import time
import os
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from ui.popup import schedule_popup


DOWNLOADS_PATH = os.path.join(os.path.expanduser("~"), "Downloads")


class DownloadHandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return

        # ignore temp / partial files
        if event.src_path.endswith((".tmp", ".crdownload", ".part")):
            return

        time.sleep(1)  # allow download to finish

        schedule_popup(event.src_path)


def start_download_watcher():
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
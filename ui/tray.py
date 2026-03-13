import threading
import pystray
from pystray import MenuItem as item
from PIL import Image, ImageDraw
import sys
import os

from core.download_watcher import start_watcher
from core.scheduler import start_scheduler
from utils.path import resource_path


def load_icon():
    """
    Loads tray icon safely.
    If icon.png is missing, creates a default icon.
    """
    try:
        return Image.open(resource_path("assets/icon.png"))
    except Exception:
        # fallback icon (blue circle)
        img = Image.new("RGB", (64, 64), "white")
        draw = ImageDraw.Draw(img)
        draw.ellipse((8, 8, 56, 56), fill="blue")
        return img


class FileAuraTray:
    def __init__(self):
        self.icon = pystray.Icon(
            "FileAuraAI",
            load_icon(),
            "FileAuraAI – Smart File Cleanup",
            menu=pystray.Menu(
                item("Exit", self.exit_app)
            )
        )

    def run(self):
        # Background services
        threading.Thread(
            target=start_watcher,
            daemon=True
        ).start()

        threading.Thread(
            target=start_scheduler,
            daemon=True
        ).start()

        # Start tray (blocking)
        self.icon.run()

    def exit_app(self, icon, item):
        icon.stop()
        sys.exit(0)

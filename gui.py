import tkinter as tk
from threading import Thread
from core.download_watcher import start_download_watcher

running = False

def start_monitoring():
    global running
    if not running:
        running = True
        status_label.config(text="Status: Monitoring", fg="green")
        Thread(target=start_download_watcher, daemon=True).start()

def stop_monitoring():
    global running
    running = False
    status_label.config(text="Status: Stopped", fg="red")

# Window
root = tk.Tk()
root.title("FileAuraAI")
root.geometry("400x250")

title = tk.Label(root, text="FileAuraAI Dashboard", font=("Arial", 16))
title.pack(pady=10)

status_label = tk.Label(root, text="Status: Stopped", font=("Arial", 12), fg="red")
status_label.pack(pady=10)

start_btn = tk.Button(root, text="Start Monitoring", command=start_monitoring, width=20)
start_btn.pack(pady=5)

stop_btn = tk.Button(root, text="Stop Monitoring", command=stop_monitoring, width=20)
stop_btn.pack(pady=5)

root.mainloop()
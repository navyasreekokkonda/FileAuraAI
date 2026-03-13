import tkinter as tk
from queue import Queue

popup_queue = Queue()


def request_popup(func, *args):
    popup_queue.put((func, args))


def start_ui_loop():
    root = tk.Tk()
    root.withdraw()

    def check_queue():
        while not popup_queue.empty():
            func, args = popup_queue.get()
            func(*args)
        root.after(500, check_queue)

    check_queue()
    root.mainloop()

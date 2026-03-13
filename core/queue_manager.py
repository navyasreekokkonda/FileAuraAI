from queue import Queue

# Global deletion queue
delete_queue = Queue()

def add_to_queue(task):
    """
    task = (id, file_path)
    """
    delete_queue.put(task)

def get_queue():
    return delete_queue

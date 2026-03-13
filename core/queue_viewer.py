def show_queue(delete_queue):
    print("\n📋 Files currently in delete queue:")

    if delete_queue.empty():
        print("📭 Queue is empty")
        return

    for idx, (task_id, file_path) in enumerate(list(delete_queue.queue), start=1):
        print(f"{idx}. TaskID={task_id} | File={file_path}")

queue = []


def enqueue(task):
    queue.append(task)
    print("Task added to queue successfully!")


def dequeue():
    if not queue:
        print("Queue is empty!")
        return None

    task = queue.pop(0)
    return task


def showQueue():
    if not queue:
        print("Queue is empty!")
        return

    print("\nQueue:")
    for task in queue:
        print(f"ID: {task['id']} | Name: {task['name']} | Status: {task['status']}")
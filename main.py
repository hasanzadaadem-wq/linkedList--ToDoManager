import tasks
import queue
import stack
from menu import showMenu


def main():
    while True:
        showMenu()

        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter task name: ")
            task = tasks.addTask(name)

            if task:
                stack.push(task)

        elif choice == "2":
            taskID = int(input("Enter task ID: "))
            name = input("Enter new task name: ")
            tasks.updateTask(taskID, name)

        elif choice == "3":
            taskID = int(input("Enter task ID: "))
            task = tasks.findTask(taskID)

            if task:
                stack.push(task)
                tasks.removeTask(taskID)

        elif choice == "4":
            tasks.showTasks()

        elif choice == "5":
            taskID = int(input("Enter task ID: "))
            task = tasks.findTask(taskID)

            if task:
                queue.enqueue(task)
            else:
                print("Task not found!")

        elif choice == "6":
            task = queue.dequeue()

            if task:
                currentTask = tasks.findTask(task["id"])

                if currentTask:
                    currentTask["status"] = "Completed"
                    print(f"Task '{currentTask['name']}' completed!")

        elif choice == "7":
            stack.undo(tasks.tasks)

        elif choice == "8":
            if not stack.stack:
                print("Task history is empty!")
            else:
                print("\nTask history:")

                for task in stack.stack:
                    print(
                        f"ID: {task['id']} | "
                        f"Name: {task['name']} | "
                        f"Status: {task['status']}"
                    )

        elif choice == "9":
            queue.showQueue()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")


main()
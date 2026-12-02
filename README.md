ToDo Manager 📝

About

ToDo Manager is a simple Python-based task management system. It allows users to create, update, remove, complete, and organize tasks through a menu-based interface.

The project uses basic data structures such as Linked List, Queue, and Stack to manage tasks and task history.

Features

- ➕ Add a new task
- ✏️ Update an existing task
- 🗑️ Remove a task
- 📋 View all tasks
- 📥 Add tasks to a queue
- ✅ Complete the next task in the queue
- ↩️ Undo the last action
- 🕘 View task history
- 📋 View the current queue

Data Structures

The project demonstrates the use of several data structures:

- Linked List — used for organizing tasks
- Queue — follows the FIFO (First In, First Out) principle
- Stack — follows the LIFO (Last In, First Out) principle and is used for task history and undo operations

Project Structure

ToDoManager/
│
├── Tasks.py
├── LinkedList.py
├── Main.py
├── Menu.py
├── queue.py
└── Stack.py

How It Works

When the program starts, the user is presented with a menu of available operations.

The user can select an option by entering its corresponding number. Tasks can then be added, modified, removed, placed in the queue, or completed.

The Stack provides an undo mechanism, while the Queue manages tasks that are waiting to be completed.

Technologies

- Python 3
- Python built-in data structures
- Object-oriented programming concepts

Status

🚧 In Progress

The project is being developed as part of a Python/data structures assignment.

Author

ToDo Manager Project

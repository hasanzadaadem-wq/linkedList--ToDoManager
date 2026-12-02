class Node:
    def __init__(self, task):
        self.task = task
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, task):
        newNode = Node(task)

        if self.head is None:
            self.head = newNode
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = newNode

    def show(self):
        if self.head is None:
            print("Linked list is empty!")
            return

        current = self.head

        while current:
            print(
                f"ID: {current.task['id']} | "
                f"Name: {current.task['name']} | "
                f"Status: {current.task['status']}"
            )
            current = current.next
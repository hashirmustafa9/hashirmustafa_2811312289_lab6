# singly_linked_list.py
# This file contains the SinglyLinkedList class implementation.

from node import Node  # Import Node class

class SinglyLinkedList:
    def __init__(self):
        """Initialize the linked list with head as None."""
        self.head = None

    def is_empty(self):
        """Check if the linked list is empty."""
        return self.head is None

    def append(self, data):
        """Add (append) a new node at the end of the list."""
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def insert(self, index, data):
        """Insert a new node at a specific index."""
        new_node = Node(data)
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head
        count = 0
        while temp and count < index - 1:
            temp = temp.next
            count += 1

        if not temp:
            print("Index out of range.")
            return

        new_node.next = temp.next
        temp.next = new_node

    def pop(self, index=None):
        """Remove a node from the list. If no index, remove last."""
        if self.is_empty():
            print("List is empty.")
            return

        # Remove first node
        if index == 0:
            self.head = self.head.next
            return

        temp = self.head
        if index is None:
            # Remove last node
            prev = None
            while temp.next:
                prev = temp
                temp = temp.next
            if prev:
                prev.next = None
            else:
                self.head = None
            return

        # Remove at specific index
        count = 0
        prev = None
        while temp and count < index:
            prev = temp
            temp = temp.next
            count += 1

        if not temp:
            print("Index out of range.")
            return

        prev.next = temp.next

    def search(self, data):
        """Search for a node by value."""
        temp = self.head
        index = 0
        while temp:
            if temp.data == data:
                return index
            temp = temp.next
            index += 1
        return -1

    def display(self):
        """Display all nodes in the list."""
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# -------------------------------
# Testing Section
# -------------------------------
if __name__ == "__main__":
    linked_list = SinglyLinkedList()

    linked_list.append(10)
    linked_list.append(20)
    linked_list.append(30)
    linked_list.display()

    linked_list.insert(1, 15)
    linked_list.display()

    linked_list.pop()
    linked_list.display()

    linked_list.pop(0)
    linked_list.display()

    pos = linked_list.search(20)
    print("Found at index:", pos)
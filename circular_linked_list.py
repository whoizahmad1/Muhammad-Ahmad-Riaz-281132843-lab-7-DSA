from node import Node


class CircularLinkedList:
    def __init__(self):
        self.head = None

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next

            current.next = new_node
            new_node.next = self.head

    def insert_begin(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head
            while current.next != self.head:
                current = current.next

            new_node.next = self.head
            self.head = new_node
            current.next = self.head 

    def insert_after(self, target, data):
        if self.head is None:
            print("List is empty. Cannot insert after target.")
            return

        new_node = Node(data)
        current = self.head

        while True:
            if current.data == target:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
            if current == self.head:
                print(f"Target value {target} not found in the list.")
                return

    def delete_node(self, key):
        if self.head is None:
            print("List is empty. Nothing to delete.")
            return

        if self.head.next == self.head and self.head.data == key:
            self.head = None
            return

        if self.head.data == key:
            last = self.head
            while last.next != self.head:
                last = last.next

            self.head = self.head.next
            last.next = self.head
            return

        current = self.head
        while current.next != self.head:
            if current.next.data == key:
                current.next = current.next.next
                return
            current = current.next

        print(f"Node with value {key} not found in the list.")

    def search(self, key):
        if self.head is None:
            return False

        current = self.head
        while True:
            if current.data == key:
                return True
            current = current.next
            if current == self.head:
                break

        return False

    def reverse(self):
        if self.head is None or self.head.next == self.head:
            return

        original_head = self.head

        last_node = self.head
        while last_node.next != self.head:
            last_node = last_node.next

        last_node.next = None

        prev = None
        current = original_head

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev
        original_head.next = self.head

    def display(self):
        if self.head is None:
            print("List is empty")
            return

        current = self.head
        elements = []

        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.head:
                break

        print(" - ".join(elements) + " - (back to head)")

    def count_nodes(self):
        if self.head is None:
            return 0

        count = 0
        current = self.head

        while True:
            count += 1
            current = current.next
            if current == self.head:
                break

        return count

    def clear(self):
        self.head = None

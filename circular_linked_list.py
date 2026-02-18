from linked_list import LinkedList
from Node import Node

class CircularLinkedList(LinkedList):

    # Override insertAt
    def insertAt(self, data, position):
        new_node = Node(data)

        if position < 0 or position > self.size:
            print("Invalid position")
            return

        # Insert at beginning
        if position == 0:
            if self.size == 0:
                self.head = new_node
                self.tail = new_node
                new_node.setNext(new_node)
            else:
                new_node.setNext(self.head)
                self.head = new_node
                self.tail.setNext(self.head)

        # Insert at end
        elif position == self.size:
            self.tail.setNext(new_node)
            new_node.setNext(self.head)
            self.tail = new_node

        # Insert in middle
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.getNext()

            new_node.setNext(current.getNext())
            current.setNext(new_node)

        self.size += 1

    # Override deleteAt
    def deleteAt(self, position):
        if position < 0 or position >= self.size:
            print("Invalid position")
            return

        # Delete first
        if position == 0:
            if self.size == 1:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.getNext()
                self.tail.setNext(self.head)

        # Delete last
        elif position == self.size - 1:
            current = self.head
            for _ in range(self.size - 2):
                current = current.getNext()
            current.setNext(self.head)
            self.tail = current

        # Delete middle
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.getNext()
            current.setNext(current.getNext().getNext())

        self.size -= 1

    def deleteFirst(self):
        self.deleteAt(0)

    def deleteLast(self):
        self.deleteAt(self.size - 1)

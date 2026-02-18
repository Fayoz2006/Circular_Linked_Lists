from circular_linked_list import CircularLinkedList
from bidirectional_node import BidirectionalNode

class CircularDoublyLinkedList(CircularLinkedList):

    def insertAt(self, data, position):
        new_node = BidirectionalNode(data)

        if position < 0 or position > self.size:
            print("Invalid position")
            return

        if self.size == 0:
            self.head = new_node
            self.tail = new_node
            new_node.setNext(new_node)
            new_node.setPrevious(new_node)

        elif position == 0:
            new_node.setNext(self.head)
            new_node.setPrevious(self.tail)
            self.head.setPrevious(new_node)
            self.tail.setNext(new_node)
            self.head = new_node

        elif position == self.size:
            new_node.setNext(self.head)
            new_node.setPrevious(self.tail)
            self.tail.setNext(new_node)
            self.head.setPrevious(new_node)
            self.tail = new_node

        else:
            current = self.head
            for _ in range(position - 1):
                current = current.getNext()

            new_node.setNext(current.getNext())
            new_node.setPrevious(current)
            current.getNext().setPrevious(new_node)
            current.setNext(new_node)

        self.size += 1

    def deleteAt(self, position):
        if position < 0 or position >= self.size:
            print("Invalid position")
            return

        if self.size == 1:
            self.head = None
            self.tail = None

        elif position == 0:
            self.head = self.head.getNext()
            self.head.setPrevious(self.tail)
            self.tail.setNext(self.head)

        elif position == self.size - 1:
            self.tail = self.tail.getPrevious()
            self.tail.setNext(self.head)
            self.head.setPrevious(self.tail)

        else:
            current = self.head
            for _ in range(position):
                current = current.getNext()

            current.getPrevious().setNext(current.getNext())
            current.getNext().setPrevious(current.getPrevious())

        self.size -= 1

    # Traversal method
    def traversal(self, forward=True):
        if self.size == 0:
            print("List is empty")
            return

        current = self.head

        if forward:
            for _ in range(self.size):
                print(current.getData(), end=" ")
                current = current.getNext()
        else:
            current = self.tail
            for _ in range(self.size):
                print(current.getData(), end=" ")
                current = current.getPrevious()

        print()

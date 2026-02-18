from Node import Node

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    # Getter for head
    def getHead(self):
        return self.head

    # Getter for tail
    def getTail(self):
        return self.tail

    # Insert at position
    def insertAt(self, data, position):
        new_node = Node(data)

        if position < 0 or position > self.size:
            print("Invalid position")
            return

        # Insert at beginning
        if position == 0:
            new_node.setNext(self.head)
            self.head = new_node
            if self.size == 0:
                self.tail = new_node

        # Insert at end
        elif position == self.size:
            self.tail.setNext(new_node)
            self.tail = new_node

        # Insert in middle
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.getNext()

            new_node.setNext(current.getNext())
            current.setNext(new_node)

        self.size += 1

    # Prepend using insertAt
    def prepend(self, data):
        self.insertAt(data, 0)

    # Append using insertAt
    def append(self, data):
        self.insertAt(data, self.size)

    # Delete at position
    def deleteAt(self, position):
        if position < 0 or position >= self.size:
            print("Invalid position")
            return

        # Delete first
        if position == 0:
            self.head = self.head.getNext()
            if self.size == 1:
                self.tail = None

        # Delete last
        elif position == self.size - 1:
            current = self.head
            for _ in range(self.size - 2):
                current = current.getNext()
            current.setNext(None)
            self.tail = current

        # Delete middle
        else:
            current = self.head
            for _ in range(position - 1):
                current = current.getNext()
            current.setNext(current.getNext().getNext())

        self.size -= 1

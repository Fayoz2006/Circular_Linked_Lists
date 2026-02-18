class Node:
    def __init__(self, data):
        self.data = data      
        self.next = None

    # Getter for data
    def getData(self):
        return self.data

    # Getter for next
    def getNext(self):
        return self.next

    # Setter for next
    def setNext(self, newNext):
        self.next = newNext

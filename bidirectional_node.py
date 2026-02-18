from Node import Node

class BidirectionalNode(Node):
    def __init__(self, data):
        super().__init__(data)
        self.previous = None  # reference to previous node

    # Getter for previous
    def getPrevious(self):
        return self.previous

    # Setter for previous
    def setPrevious(self, newPrevious):
        self.previous = newPrevious

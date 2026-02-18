# Linked Lists Assignment

- Student Name: Kambarov Fayozjon
- Course: Data Structures and Algorithms 2, Spring 2026

## Files
- node.py: `Node` class used by all linked lists
- bidirectional_node.py: `BidirectionalNode` class (extends Node with previous pointer)
- linked_list.py: singly-linked list implementation
- circular_linked_list.py: circular singly-linked list implementation
- circular_doubly_linked_list.py: circular doubly-linked list implementation

## Time Complexities

LinkedList (`linked_list.py`):
- insertAt(position, value): O(n)
- deleteAt(position): O(n)
- prepend(value): O(n) (calls insertAt)
- append(value): O(n) (calls insertAt)
- getHead(): O(1)
- getTail(): O(1)

CircularLinkedList (`circular_linked_list.py`):
- insertAt(position, value): O(n)
- deleteAt(position): O(n)
- deleteFirst(): O(n) (calls deleteAt)
- deleteLast(): O(n) (calls deleteAt)

CircularDoublyLinkedList (`circular_doubly_linked_list.py`):

- insertAt(position, value): O(n)
- deleteAt(position): O(n)
- traversal(forward=True): O(n)

## Academic Integrity Agreement

“As a student of Samarkand International University of Technology (SIUT), I certify that the work presented in this assignment is my own. I understand that copying answers, sharing answers, letting others complete this assignment, and similar acts outlined in SIUT's policy on academic integrity/misconduct constitute academic fraud and will result in a zero grade given for this assignment and other disciplinary measures.”
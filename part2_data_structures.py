# Arrays
class Array:
    def __init__(self):
        # Python's built-in list is used to simulate a dynamic array,
        # allowing elements to be stored in contiguous memory.
        self.data = []

    def insert(self, value):
        # New elements are added at the end of the array.
        # Appending avoids shifting existing elements and is
        # efficient for most insert operations.
        self.data.append(value)

    def delete(self, value):
        # Removing by value requires searching for the element first.
        # If found, all following elements are shifted one position left.
        if value in self.data:
            self.data.remove(value)

    def access(self, index):
        # Arrays support direct indexing, allowing any valid element
        # to be accessed in constant time.
        if 0 <= index < len(self.data):
            return self.data[index]
        return None

    def display(self):
        print(self.data)

# Matrix
class Matrix:
    def __init__(self, rows, cols):

        # The matrix is represented as a list of lists,
        # where each inner list corresponds to one row.
        self.matrix = []

        for i in range(rows):
            row = []

            # Every position is initialized to zero so that
            # each cell has a valid starting value.
            for j in range(cols):
                row.append(0)

            self.matrix.append(row)

    def insert(self, row, col, value):
        # Updating a matrix element only requires accessing
        # the specified row and column indices.
        self.matrix[row][col] = value

    def access(self, row, col):
        # Matrix indexing provides direct access to any cell
        # without searching through the structure.
        return self.matrix[row][col]

    def display(self):
        for row in self.matrix:
            print(row)

# Stack
class Stack:

    def __init__(self):
        # The end of the list represents the top of the stack,
        # making push and pop efficient.
        self.stack = []

    def push(self, value):
        # Every new element becomes the new top of the stack,
        # following the Last-In, First-Out (LIFO) principle.
        self.stack.append(value)

    def pop(self):
        # Removing is only possible if the stack contains elements.
        # The last inserted element is removed first.
        if self.is_empty():
            return None
        return self.stack.pop()

    def peek(self):
        # Peek returns the current top element without modifying
        # the contents of the stack.
        if self.is_empty():
            return None
        return self.stack[-1]

    def is_empty(self):
        # An empty stack contains no elements and therefore
        # cannot perform pop or peek operations.
        return len(self.stack) == 0

# Queue
class Queue:

    def __init__(self):
        # The list stores queue elements in arrival order.
        # The front is at index 0 and the rear is at the end.
        self.queue = []

    def enqueue(self, value):
        # New elements always enter from the rear of the queue,
        # preserving the First-In, First-Out (FIFO) ordering.
        self.queue.append(value)

    def dequeue(self):
        # The element that has waited the longest is removed first.
        # Removing from the front shifts the remaining elements.
        if self.is_empty():
            return None
        return self.queue.pop(0)

    def front(self):
        # Returns the next element to leave the queue
        # without removing it.
        if self.is_empty():
            return None
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

# Singly Linked List
class Node:

    def __init__(self, data):
        # Each node stores one value and a reference
        # to the next node in the sequence.
        self.data = data
        self.next = None

class LinkedList:

    def __init__(self):
        # The head always points to the first node.
        # If the list is empty, the head is None.
        self.head = None

    def insert(self, data):

        # Create a new node before linking it into the list.
        new_node = Node(data)

        # If the list is empty, the new node becomes the head.
        if self.head is None:
            self.head = new_node
            return

        current = self.head

        # Since linked lists do not support direct indexing,
        # each node must be visited until the last node is reached.
        while current.next:
            current = current.next

        # Attach the new node to the end of the list.
        current.next = new_node

    def delete(self, value):

        # Nothing can be removed from an empty list.
        if self.head is None:
            return

        # If the first node matches the value,
        # simply move the head to the next node.
        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        # Traverse the list until the node before the target
        # is found so its link can be updated.
        while current.next:

            if current.next.data == value:

                # Skip the matching node by connecting the current
                # node directly to the following node.
                current.next = current.next.next
                return

            current = current.next

    def traverse(self):

        # Visit every node one by one because linked lists
        # do not allow random access.
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")

# Testing
if __name__ == "__main__":

    # Demonstrate basic array operations.
    print("Array")
    arr = Array()
    arr.insert(10)
    arr.insert(20)
    arr.insert(30)
    arr.display()
    print(arr.access(1))
    arr.delete(20)
    arr.display()

    # Demonstrate matrix insertion and access.
    print("\nMatrix")
    mat = Matrix(2, 2)
    mat.insert(0, 0, 5)
    mat.insert(1, 1, 8)
    mat.display()

    # Demonstrate stack operations.
    print("\nStack")
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    print(s.pop())
    print(s.peek())

    # Demonstrate queue operations.
    print("\nQueue")
    q = Queue()
    q.enqueue(100)
    q.enqueue(200)
    q.enqueue(300)
    print(q.dequeue())
    print(q.front())

    # Demonstrate linked list insertion, traversal, and deletion.
    print("\nLinked List")
    ll = LinkedList()
    ll.insert(10)
    ll.insert(20)
    ll.insert(30)
    ll.traverse()
    ll.delete(20)
    ll.traverse()
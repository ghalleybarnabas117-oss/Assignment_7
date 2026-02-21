class Patient:
    pass # Delete this line and implement the Patient class

    """
    Represents a patient with urgency priority.
    Lower urgency value = higher priority.
    """
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency


class MinHeap:
    pass # Delete this line and implement the MinHeap class

    """
    Min-heap priority queue for emergency patients.
    """
    def __init__(self):
        self.data = []

    # HELPERS 
    def parent(self, i): return (i - 1) // 2
    def left(self, i): return 2 * i + 1
    def right(self, i): return 2 * i + 2

    def heapify_up(self, index):
        while index > 0:
            p = self.parent(index)
            if self.data[index].urgency < self.data[p].urgency:
                self.data[index], self.data[p] = self.data[p], self.data[index]
                index = p
            else:
                break

    def heapify_down(self, index):
        size = len(self.data)
        while True:
            smallest = index
            left = self.left(index)
            right = self.right(index)

            if left < size and self.data[left].urgency < self.data[smallest].urgency:
                smallest = left
            if right < size and self.data[right].urgency < self.data[smallest].urgency:
                smallest = right

            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    # OPERATIONS 
    def insert(self, patient):
        self.data.append(patient)
        self.heapify_up(len(self.data) - 1)

    def peek(self):
        if not self.data:
            return None
        return self.data[0]

    def remove_min(self):
        if not self.data:
            return None

        root = self.data[0]
        last = self.data.pop()

        if self.data:
            self.data[0] = last
            self.heapify_down(0)

        return root

    def print_heap(self):
        print("Current Queue: - emergency_queue.py:78")
        for p in self.data:
            print(f"{p.name} ({p.urgency}) - emergency_queue.py:80")


# Test your MinHeap class here including edge cases

# TESTING 
if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))
    heap.insert(Patient("Riley", 2))

    heap.print_heap()

    print("\nPeek: - emergency_queue.py:95", heap.peek().name)

    print("\nServing patients: - emergency_queue.py:97")
    while heap.peek():
        served = heap.remove_min()
        print("Served: - emergency_queue.py:100", served.name)
        heap.print_heap()
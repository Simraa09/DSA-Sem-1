# CPU Process Scheduling Using Priority Queue

class PriorityQueue:
    def __init__(self):
        self.queue = []

    # Add Process (Enqueue)
    def enqueue(self, pid, name, priority):
        self.queue.append([pid, name, priority])

    # Execute Process (Dequeue)
    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue is empty")
            return

        # Find the process with the highest priority
        curr = 0
        for i in range(1, len(self.queue)):
            if self.queue[i][2] < self.queue[curr][2]:
                curr = i
        print("Executed:", self.queue.pop(curr))

    # View Next Process
    def display_next(self):
        if len(self.queue) == 0:
            print("Queue is empty")
            return

        # Find the next process to be executed
        curr = 0
        for i in range(1, len(self.queue)):
            if self.queue[i][2] < self.queue[curr][2]:
                curr = i
        print("Next Process:", self.queue[curr])

    # Display All Processes
    def display_all(self):
        if len(self.queue) == 0:
            print("Queue is empty")
            return

        # Sort processes based on priority
        curr = sorted(self.queue, key=lambda x: x[2])
        for process in curr:
            print(process)

    # Count Pending Processes
    def count(self):
        print("Total Processes:", len(self.queue))


# Create Priority Queue object
pq = PriorityQueue()

# Insert processes into the queue
pq.enqueue(101, "Chrome", 3)
pq.enqueue(102, "System", 1)
pq.enqueue(103, "Editor", 2)
pq.enqueue(104, "Background", 4)

# View the next process
pq.display_next()

# Display all pending processes
print("\nDisplay All Processes")
pq.display_all()
print()

# Display total number of processes
pq.count()
print()

# Execute the highest-priority process
pq.dequeue()

class PriorityQueue:

    def __init__(self):
        self.queue = []

    def enqueue(self, value, priority):
        self.queue.append((priority, value))


    def dequeue(self):
        if not self.queue:
            return None
            



        highest = 0

        for i in range(1, len(self.queue)):
            if self.queue[i][0] < self.queue[highest][0]:
                highest = i

        return self.queue.pop(highest)

    def display(self):
        print(self.queue)


pq = PriorityQueue()

pq.enqueue("Study", 3)
pq.enqueue("Emergency", 1)
pq.enqueue("Exercise", 2)

print(pq.dequeue())
print(pq.dequeue())
print(pq.dequeue())

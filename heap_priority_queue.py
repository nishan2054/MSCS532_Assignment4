import heapq
import time

class Task:
    def __init__(self, task_id, priority, arrival_time=None, deadline=None):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time or time.time()
        self.deadline = deadline

    def __lt__(self, other):
        return self.priority < other.priority  # min-heap by default

    def __repr__(self):
        return f"Task(ID={self.task_id}, priority={self.priority})"

class PriorityQueue:
    def __init__(self, use_max_heap=False):
        self.heap = []
        self.use_max_heap = use_max_heap

    def insert(self, task):
        if self.use_max_heap:
            heapq.heappush(self.heap, (-task.priority, task))
        else:
            heapq.heappush(self.heap, (task.priority, task))

    def extract(self):
        if not self.heap:
            return None
        _, task = heapq.heappop(self.heap)
        return task

    def change_priority(self, task_id, new_priority):
        for i, (_, t) in enumerate(self.heap):
            if t.task_id == task_id:
                t.priority = new_priority
                heapq.heapify(self.heap)
                break

    def is_empty(self):
        return len(self.heap) == 0

if __name__ == "__main__":
    pq = PriorityQueue(use_max_heap=True)
    pq.insert(Task("A", 3))
    pq.insert(Task("B", 5))
    pq.insert(Task("C", 1))

    print("Extracting tasks by priority:")
    while not pq.is_empty():
        print(pq.extract())

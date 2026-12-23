# Decisions agreed with the "interviewer":
# - Rotation is an index into on-shift nurses; it advances past whoever got the task.
# - Completing a task does not change whose turn it is.
import math
from collections import defaultdict, deque


class Assigner:
    def __init__(self):
        self._nurses: list[str] = []            # rotation order
        self._capacity: dict[str, float] = {}
        self._open = defaultdict(list)          # nurse -> open task ids
        self._owner: dict[str, str] = {}        # task id -> nurse
        self._queues = {"urgent": deque(), "routine": deque()}
        self._next = 0

    def add_nurse(self, name, capacity=None):
        self._nurses.append(name)
        self._capacity[name] = math.inf if capacity is None else capacity

    def assign(self, task, priority="routine"):
        nurse = self._next_with_room()
        if nurse is None:
            self._queues[priority].append(task)
            return None
        self._give(task, nurse)
        return nurse

    def tasks_for(self, nurse):
        return list(self._open.get(nurse, []))

    def waiting(self):
        return [*self._queues["urgent"], *self._queues["routine"]]

    def complete(self, task):
        nurse = self._owner.pop(task, None)
        if nurse is None:
            return False
        self._open[nurse].remove(task)
        self._drain()
        return True

    def off_shift(self, nurse):
        index = self._nurses.index(nurse)
        del self._nurses[index]
        if index < self._next:
            self._next -= 1
        if self._next >= len(self._nurses):
            self._next = 0
        for task in self._open.pop(nurse, []):
            del self._owner[task]
            self.assign(task)

    def _next_with_room(self):
        for offset in range(len(self._nurses)):
            index = (self._next + offset) % len(self._nurses)
            nurse = self._nurses[index]
            if len(self._open[nurse]) < self._capacity[nurse]:
                self._next = (index + 1) % len(self._nurses)
                return nurse
        return None

    def _give(self, task, nurse):
        self._open[nurse].append(task)
        self._owner[task] = nurse

    def _drain(self):
        while self.waiting():
            nurse = self._next_with_room()
            if nurse is None:
                return
            queue = self._queues["urgent"] or self._queues["routine"]
            self._give(queue.popleft(), nurse)

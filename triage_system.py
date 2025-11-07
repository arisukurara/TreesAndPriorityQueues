import heapq

class TriageSystem:
    arrival_counter = 0
    
    def __init__(self):
        self.queue = []
    
    @classmethod
    def next_arrival_order(cls):
        current = cls.arrival_counter
        cls.arrival_counter += 1
        return current
    
    def add_patient(self, name, severity):
        if not name:
            raise ValueError("Patient name can't be empty")
        if severity < 1 or severity > 5:
            raise ValueError("Severity must be between 1 and 5")
        
        arrival = TriageSystem.next_arrival_order()
        priority = (-severity, arrival)
        patient = (priority, name, severity)
        heapq.heappush(self.queue, patient)
    
    def process_next(self):
        if self.is_empty():
            return None
        else:
            priority, name, severity = heapq.heappop(self.queue)
            return (name, severity)
    
    def peek_next(self):
        if self.is_empty():
            return None
        else:
            priority, name, severity = self.queue[0]
            return (name, severity)
    
    def is_empty(self):
        if len(self.queue) == 0:
            return True
        else:
            return False
    
    def size(self):
        return len(self.queue)
    
    def clear(self):
        self.queue = []



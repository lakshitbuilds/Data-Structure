class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, vehicle):
        if (self.rear + 1) % self.size == self.front:
            print("Queue Full")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = vehicle
        print(vehicle, "Entered")

    def dequeue(self):
        if self.front == -1:
            print("Queue Empty")
            return

        print(self.queue[self.front], "Exited")

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    def display(self):
        if self.front == -1:
            print("Queue Empty")
            return

        i = self.front
        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size
        print()


q = CircularQueue(5)

q.enqueue("Car")
q.enqueue("Bus")
q.enqueue("Bike")
q.enqueue("Truck")
q.enqueue("Van")

q.display()

q.dequeue()
q.dequeue()

q.enqueue("Taxi")
q.display()
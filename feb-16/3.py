class node:
    def __init__(self, index):
        self.index = index
        self.prev = None
        self.next = None
class dll:
    def __init__(self):
        self.front = None
        self.rear = None
    def isempty(self):
        return self.front is None

    def insertrear(self, index):
        newnode = node(index)
        if self.rear is None:
            self.front = self.rear = newnode
            return
        self.rear.next = newnode
        newnode.prev = self.rear
        self.rear = newnode
    def deletefront(self):
        if self.front is None:
            return
        if self.front == self.rear:
            self.front = self.rear = None
            return
        self.front = self.front.next
        self.front.prev = None
    def deleterear(self):
        if self.rear is None:
            return
        if self.front == self.rear:
            self.front = self.rear = None
            return
        self.rear = self.rear.prev
        self.rear.next = None
    def getfront(self):
        if self.front:
            return self.front.index
        return None
    def getrear(self):
        if self.rear:
            return self.rear.index
        return None
arr = list(map(int, input("Enter array elements: ").split()))
k = int(input("Enter window size: "))
n = len(arr)
dq = dll()
for i in range(n):
    if not dq.isempty() and dq.getfront() <= i - k:
        dq.deletefront()
    while not dq.isempty() and arr[dq.getrear()] < arr[i]:
        dq.deleterear()
    dq.insertrear(i)
    if i >= k - 1:
        print(arr[dq.getfront()], end=" ")
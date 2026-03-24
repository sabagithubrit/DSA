class hashtable:
    def __init__(self,size):
        self.size=size
        self.table=[[]for _ in range(size)]
    def hash_function(self,key):
        return sum(ord(c) for c in key)%self.size
    def insert(self,key):
        index=self.hash_function(key)
        self.table[index].append(key)
    def display(self):
        for i in range(self.size):
            print(f"index{i}->{self.table}")
size=int(input("Enter hashtable size:"))
ht=hashtable(size)
n=int(input("Enter number of items:"))
for _ in range(n):
    s=input("Entr a string:")
    ht.insert(s)
ht.display()


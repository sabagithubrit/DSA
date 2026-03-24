class node:
    def __init__(self,data):
        self.data=data
        self.next=None
def insert_end(head,value):
        new_node=node(value)
        if head is None:
            return new_node
        temp=head
        while temp.next:
            temp=temp.next
        temp.next=new_node
        return head
def delete_end(head):
     if head is None:
          print("linked list emoty!!!!")
          return None
     if head.next is None:
          return None
     temp=head
     while temp.next.next:
          temp=temp.next
          temp.next=None
          return head
def print_list(head):
    temp=head
    while temp:
        print(temp.data,end="->")
        temp=temp.next
    print("tail")
head=None
n=int(input("Enter number of nodes:"))
for i in range(n):
    val=int(input("enter value:"))
    head=insert_end(head,val)
print("single linked list before delete:",print_list(head))
head=delete_end(head)
print("single linked list after delete:",print_list(head))
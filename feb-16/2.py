values=list(map(int,input("enter values in a BST pattern:").split()))
class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def insert(root,value):
    if root is None:
        return node(value)
    if value<root.data:
        root.left=insert(root.left,value)
    else:
        root.right=insert(root.right,value)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end=" ")
        inorder(root.right)
def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)
def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data,end=" ")

root=None
for v in values:
    root=insert(root,v)
print("Inorder Traversal",inorder(root))
print("preorder Traversal",preorder(root))
print("postorder Traversal",postorder(root))


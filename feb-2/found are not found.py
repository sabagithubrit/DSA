#element if found and print if not found also:
arr=list(map(int,input("Enter the elements of the array separated by space:").split()))
key=int(input("Enter the element to be searched:"))
for i in arr:
    if i==key:
        print("element found at index",arr.index(i))
        break
    else:
        print("element not found")

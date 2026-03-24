#write a code to search an element in an array and print the index value of that element
arr= list(map(int, input("Enter elements with spaces: ").split()))
key= int(input("Enter the element to be searched: "))
found= False
for i in range(len(arr)):
    if arr[i] == key:
        print("Element found at index:" , i)
        found= True
        break
if not found :
    print("Element doesnt exist in the array")
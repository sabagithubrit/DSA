#add a value 10 for each element in an array by traversing through it
nums= list(map(int, input("Enter elements with space separation").split()))
for i in nums:
    i+=10
    print(i, end=" ")
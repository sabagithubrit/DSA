#write a code to find the missing number in a series of array
arr=list(map(int,input("Enter values with spaces:").split()))
n= len(arr)+1
e_sum= n*(n+1)//2
arr_sum= sum(arr)
print("Missing number:", e_sum-arr_sum)
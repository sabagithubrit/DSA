#sum of n numbers using linear recursion
def linear(n):
    if n==0:
        return 0
    return n+linear(n-1)
n=int(input("Enter a number:"))
print("sum:",linear(n))
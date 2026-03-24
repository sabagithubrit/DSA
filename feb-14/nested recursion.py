#write a code to convert a number to zero by using a nested recursion
def convert(n):
    if n<=0:
        return 0
    return convert(convert(n-1))
n=int(input("Enter a number:"))
print(convert(n))
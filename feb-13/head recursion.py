def head(n):
    if n==0:
        return 0
    head(n-1)
    print(n)
n=int(input("Enter n:"))
head(n)
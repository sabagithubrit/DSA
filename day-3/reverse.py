n= int(input("Enter a number : "))
rev= 0
while n!=0:
    d= n%10
    print(d,end='')
    n//=10

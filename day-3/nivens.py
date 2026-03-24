num= int(input("Enter a number: "))
copy=num
sum=0
while num!=0:
    d=num%10
    sum+=d
    num//=10
if copy%sum==0:
    print(copy, " is nivens number")
else:
    print(copy, " is not a nivens number")



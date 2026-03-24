#write a code to print a lexiographical small string after rotation
s=input("Enter the string: ")
res=s
for i in range(1,len(s)):
    rotated=s[i:]+s[:i]
    if rotated <res:
        res= rotated
print(res)
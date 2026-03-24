#write a code to remove duplicate elements
s=input()
res=""
for ch in s:
    if ch not in res:
        res+= ch
print(res)
#write a code to check two strings are isomorphic or not
s1=input("Enter first string:")
s2=input("Enter second string:")
map1= {}
map2= {}
flag= True
for a,b in zip(s1, s2):
    if (a in map1 and map1[a] != b) or (b in map2 and map2[b] !=a):
        flag=False
        break
    map1[a]=b
    map2[b]=a
print(flag)

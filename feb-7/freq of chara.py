#write a code to count the frequency of characters in a given string
s=input("Enter a string: ")
#freq={}
for ch in set(s):
    print(ch, s.count(ch))
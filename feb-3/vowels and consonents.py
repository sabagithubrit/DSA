#write a code to check the number of vowels and consonents in a given user defined string
word=input("Enter a string:")
v=0
c=0
for i in word:
    if i.isalpha():
        if i.lower() in 'aeiou':
            v+=1
        else:
            c+=1
print("Number of vowels:", v)
print("Number of consonets:", c)

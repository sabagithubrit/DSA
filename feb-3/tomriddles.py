#write a code to prove 2 strings are tomriddles anagram each other
s1= input("Enter a string1:").replace(" ", "")
s2= input("Enter a string2:").replace(" ", "")
s1= s1.lower()
s2= s2.lower()
if sorted(s1)==sorted(s2):
    print(s1,"IS anagram with ", s2)
else:
    print(s1,"is anagram with" , s2)
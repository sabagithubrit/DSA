#write a code to back track all the permutations of a string 
#1.choose a character
#2.recur for remaining characters
#undo choice (back-track)
def combinations(s, result= " "):
    if len(s)==0:
        print(result)
        return
    for i in range(len(s)):
        ch= s[i]
        remain= s[:i]+s[i+1:]
        combinations(remain,result+ch)

s=input("Enter string:")
combinations(s)
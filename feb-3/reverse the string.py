#write a code to reverse the string using traversal method
word= input("Enter a string: ")
reversed_word= ""
for i in word:
    reversed_word= i +reversed_word
print("Reversed string is:", reversed_word)
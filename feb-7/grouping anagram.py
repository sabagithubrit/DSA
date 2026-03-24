#grouping anagrams
words=input().split()
groups= {}
for word in words:
    key="".join(sorted(word))
    if key not in groups:
        groups[key]= []
    groups[key].append(word)
result= []
for group in groups.values():
    result.append(group)
print("Grouped anagrams: ")
for group in result:
    print(list(group))
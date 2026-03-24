#sorted or sortings
nums = [64,34,25,12,22,11,90]
nums.sort()
print(nums)
nums.sort(reverse= True)
print(nums)
name ="parveen"
rev_name = "".join(sorted(name))
print(rev_name)
fruits = ['apple','orange','banana','apricot']
fruits.sort()
print(fruits)
languages=['python','java','c++',"javascript",'c','go']
languages.sort(key=len,reverse=True)
print(languages)
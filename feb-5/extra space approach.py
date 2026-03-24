#[extra space approach/ auxillary array approach]
#write a code to move all the zero to that end of an array[20,0,30,0,0,100,120]
arr= list(map(int,input("Enter elements:").split()))
result= []
zeros= 0
for num in arr:
    if num !=0:
        result.append(num)
    else:
        zeros+=1
result.extend([0] * zeros)
print("result",result)
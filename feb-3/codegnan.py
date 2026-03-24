s="codegnan"
for i in range(1, len(s)+1):
    print(" ".join(s[:i]))

for i in range(len(s) -1, 0, -1):
    print(" ".join(s[:i]))
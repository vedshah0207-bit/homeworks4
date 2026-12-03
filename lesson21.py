dict = {1: "hello", 1: "how", 2: "are", 1: "you"}
k = 1
ctr = 0

for i in dict:
    if i == k:
        ctr += 1

print("The key 1 has been found", ctr, "many times.")
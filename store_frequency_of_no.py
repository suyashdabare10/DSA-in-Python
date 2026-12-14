num = [1,2,4,5,4,3,3,2]
dictiornary = {}
count = 0

for n in num:
    for j in num:
        if n == j:
            count = count + 1
    dictiornary[n] = count
    count = 0     

print(dictiornary)           

# TC = O(n^2)




# Optimized Approach TC = O(n)

num = [1,2,4,5,4,3,3,2]

dictionary = {}

for n in num:
    if n in dictionary:
        dictionary[n] += 1
    else:
        dictionary[n] = 1

print(dictionary)             
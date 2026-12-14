# n = [1,3,5,6,2,4,3,5,6]                           
# m = [1,111,4,5,3,2,8]

# hash_list = [0] * 11

# for num in n:
#     hash_list[num] += 1

# for num in m:
#     if num > 10 or num < 0:
#         print(num,":", 0)
#     else:
#         print(num,":",hash_list[num])    

# TC = O(n + m)



# Now by using dictionary    
n = [1,3,5,6,2,4,3,5,6]                           
m = [1,111,4,5,3,2,8]

dict = {}

for num in n:
    if num in dict:
        dict[num] += 1
    else:
        dict[num] = 1

for num in m:
    if num in n:
        print(num,":",dict[num])
    else:
        print(num,":",0)    
        

# TC = O(n + m)

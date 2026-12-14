n = "absbdcbtyertyst"
m = ["a", "b", "c", "d", "s", "x", "e", "r", "t", "y", "z"]

hash_list = [0] * 26

for ch in n:
    ascii_value = ord(ch) - 97
    hash_list[ascii_value] += 1

for ch in m:
    ascii_value = ord(ch) - 97
    print(ch,":",hash_list[ascii_value])    


# TC = O(n + m)
# SC = O(1)
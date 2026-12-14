num = 153
length = len(str(num))
n = num
total = 0

while num > 0:
    last_digit = num % 10
    number_to_add = last_digit ** length
    total = total + number_to_add
    num = num // 10


if total == n:
    print("The Number is Armstrong Number")  
else:
    print("The Number is Not an Armstrong Number")          
    
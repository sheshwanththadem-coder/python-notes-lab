import math
num = int(input("enter a number:"))
temp = num 
total = 0
while temp> 0:
        digit =  % 10
        total += math.factorial(digit)
        temp //= 10
if total == num:
        print(num,"is a strong number")
else:
       print(num,"is not a strong number")  
       

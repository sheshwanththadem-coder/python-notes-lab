num =int(input("enter a number"))
count=0
for i in range(1,num+1):
    if(num%i==0):#13%1==0,13%2==0,13%3==0
        count+=1 #count=1,count=2
if(count==2):
    print("the given number is a prime number")
else:
    print("the given number is a not a prime number")


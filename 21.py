for number in range(1,6):
    if number ==3:
        print("skipping number 3")
        continue

#skip negative number
list1 =[1,-2,3,-4,5]
for num in list1:
    if num<0:
        continue
    print(num)

 #skip multiple of 3
a=[1,2,3,4,5,6,7,8,9,0,1,12,13,15,17,30]
for num in a:
    if num%3==0:
     print("non multiples of 3")
     continue
    print(num)
            


#import 
import array
numbers=array.array('i',[1,2,3,4,5])
print(numbers)
#float array
floats=array.array('f',[1.1,2.2,3.3])
print(floats)
#accesing elements
nums=array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])
#slicing arrays 
nums=array.array('i',[0,20,30,40,50])
print(nums[1:4])
print(nums[::-1])
#adding elements 
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)
#removing elements
num=array.array('i',[10,23,20,40,50])
num.insert(2,15)
num.remove(10)
print(num)

print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))




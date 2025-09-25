#questions
import array
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(nums[0])
print(nums[9])



#2nd question
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(nums[2:5])


#3rd question
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(nums[-4:])


#4th question
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(nums[::2])


#5th question
nums=array.array('i',[5,10,15,20,25,30])
slice_arr=nums[:4]
total=0
for i in slice_arr:
    total+=i
    print("slidced array",slice_arr)
    print("sum:",total)

#6th question
nums=array.array('i',[1,2,3,4,5,6,7,8,9,10])
print(nums[::-1])


import numpy as np
arr1=np.array([1,2,3,4,5])
print(arr1)
arr2=np.array([[1,2,3],[4,5,6]])
print(arr2)

import array
a=array.array('i',[1,2,3])
b=array.array('i',[4,5,6])
result=array.array('i',[a[i]+b[i] for i in range(len(a))])
print(result)


a=np.array([1,2,3])
b=np.array([4,5,6])
result=a+b
print(result)


arr=np.array([1,2,3,4,5])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)

import numpy as np
print(np.zeros(5))
print(np.ones(5))
print(np.arange(1,10,2))

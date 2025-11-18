import numpy as np

arr1 = np.array([[1, 2, 3, 4, 5],[5,4,3,2,1]])
arr2 = np.array([6,7,8,9,10,11])
arr3= np.array([12,13,14,15,16,17])

# print(arr1.shape)
# print(arr2.shape)

# arr3 = arr2.reshape(3,2)

# print(arr3)

# print(arr1.reshape(-1))

# for x in arr1:
#     print(x)

# for x in arr1:
#     for y in x:
#         print(y)

# for x in np.nditer(arr1):
#     print(x)

# for idx,x in np.ndenumerate(arr1):
#     print(idx,x)

# arr4 = np.concatenate((arr2,arr3),axis = 0)
# arr4 = np.stack((arr2,arr3),axis = 1)
# arr4 = np.hstack((arr2,arr3))
# arr4 = np.vstack((arr2,arr3))
# arr4 = np.dstack((arr2,arr3))


# arr5 = np.array_split(arr3,3)
# print(arr5)

arr = np.array([41, 42, 43, 44])

# Create an empty list
filter_arr = []

# go through each element in arr
for element in arr:
  # if the element is higher than 42, set the value to True, otherwise False:
  if element > 42:
    filter_arr.append(True)
  else:
    filter_arr.append(False)

newarr = arr[filter_arr]

print(filter_arr)
print(newarr)

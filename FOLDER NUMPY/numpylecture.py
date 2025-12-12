print("hello world");
import numpy as np;



# arr1d = np.array([1,2,3,4,5]);
# print(arr1d);
# arr2d = np.array([[1,2,3], [4,5,6]]);
# print(arr2d);


# arrlist = [1,2,3]; ##list
# print(arrlist*2);

# arrarray =np.array([1,2,3,4,5]); ##array
# print(arrarray*2);

# import time;
# start = time.time();
# py_list = [i*2 for i in range(1000000)];
# print(time.time()-start);

# start = time.time();
# np_array = np.arange(1000000)*2;
# print(time.time()-start);


# zeros = np.zeros([3,4]);
# print(zeros);
# ones = np.ones([2,3]);
# print(ones);


# full = np.full((2,2),7);
# print(full);
# random = np.random.random((2,3));
# print(random);
# sequence = np.arange(0,11,2);
# print(sequence);

## vector , matrix , tensor;;;;
# vector = np.array([1,2,3]);
# print(vector);

# matrix = np.array([[1,2,3], [4,5,6]]);
# print(matrix);

# tensor = np.array([[1,2], [3,4],[5,6]]);
# print(tensor);


## array properties;;

# arr = np.array([[1,2,3], [4,5,6]]);
# print(arr.shape);
# print(arr.ndim);
# print(arr.size);
# print(arr.dtype);

## array reshaping;
# arr = np.arange(12);
# print(arr);

# reshaped = arr.reshape((3,4));
# print(reshaped);

# flattened = reshaped.flatten();
# print(flattened);

# ##returns views instead of copy;;
# raveled = reshaped.ravel();
# print(raveled); 

# transpose = reshaped.T;
# print(transpose);



######## operations ;;
# arr = np.array([1,2,3,4,5,6,7,8,9]);
# print(arr[2:7]);
# print(arr[1:8:2]);
# print(arr[-3]);


# arr_2d = np.array([[1,2,3],[4,5,6],[7,8,9]]);
# print(arr_2d[1,2]);
# print(arr_2d[1]);
# print(arr_2d[:,1]);


## sorting;;
# unsorted = np.array([3,1,4,1,5,9,2,6]);
# print(np.sort(unsorted));

# arr_2d_unsorted = np.array([[3,1],[1,2],[2,3]]);
# print(np.sort(arr_2d_unsorted, axis = 0)); # column
# print(np.sort(arr_2d_unsorted, axis =1)); # rows



#filter
numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
even_number = numbers[numbers % 2 == 0]
print("Even numbers", even_number)


##filter with mask
mask = numbers > 5
print("Numbers greater than 5 ", numbers[mask])

##fancy ing vs np.where();
indices = [0, 2, 4]
print(numbers[indices])

where_result = np.where(numbers > 5)
print(where_result)
print("NP where", numbers[where_result])


condition_array = np.where(numbers > 5, "true",  "false")
print(condition_array);


#3adding and removing;
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

combined = np.concatenate((arr1, arr2))
print(combined)

## array compatibility
a = np.array([1, 2, 3])
b = np.array([4, 5, 6, 7])
c = np.array([7, 8, 9])

print("Compatibility shapes", a.shape == b.shape)


original = np.array([[1, 2], [3, 4]])
new_row = np.array([[5, 6]])

with_new_row = np.vstack((original, new_row))
print(original)
print(with_new_row)

new_col = np.array([[7], [8]])
with_new_col = np.hstack((original, new_col))
print("With new column", with_new_col)


arr = np.array([1, 2, 3, 4, 5])
deleted = np.delete(arr, 2)
print("Array after deletion: ", deleted)

#1.create an array of integers and print the first elements and the last elements using indexing
import array
arr= array.array('i',[10,20,30,40,50])
print("First Element:",arr[0])
print("Last Element:",arr[-1])

#print the elements from index 2 to 5(inclusive of index 2,exclusive of index 5)
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[2:5]
print("sliced array:",slice_arr)

#3.slice with negative indicates
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[-5:-2]
print("sliced array with negative indicates:", slice_arr)

#4.print every second element at the array starting from the beggining
import array
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[1::2]
print("Every second element:",slice_arr)

#5.given the array[5,10,15,20,25,30] slice the first 4 element and calculate their sum
import array
arr = array.array('i',[5,10,15,20,25,30])
#slicefirst 4 elements
slice_arr = arr[:4]
#calculate sum using a loop
total = 0
for num in slice_arr:
    total += num
    print("sliced array:", slice_arr)
    print("sum:",total)

#reverse array
import array
numbers = array.array('i',[1,2,3,4,5])
reversed_arr = numbers[::-1]
print("reversed array:",reversed_arr)

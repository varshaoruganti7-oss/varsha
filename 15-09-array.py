#create integer array
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

#creat float array
import array
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

##opperations on arrays
#1.accessing elements(indexing)
import array
nums = array.array('i',[10,20,30,40,])
print(nums[0])
print(nums[2])

#2.slicing array
import array
nums=array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#3.adding elements
import array
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)

#insert at specific index ->.insert(index,value)
nums.insert(1,10)
print(nums)

#4.removing elements
nums.remove(10)
print(nums)

#remove elements by index
del nums[0]
print(nums)
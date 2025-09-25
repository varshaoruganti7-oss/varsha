fruits = ['apple', 'banana', 'mango']
print(fruits)

fruits = ['apple', 'banana', 'mango']
       
fruits.append ("orange")
print(fruits)

#removing
fruits =['apple', 'banana', 'mango', 'grapes']
fruits = 'grapes'
print(fruits)

#changing an element
fruits =['apple', 'banana', 'mango', 'grapes']
fruits[1] = 'grapes'
print(fruits)
#access elements from a list
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[0]) #First fruit
print(fruits[-1]) #last fruit
#sort the list
numbers = [5,2,9,1,7]
numbers.sort()
print(numbers)
#access elements in a tuple
colours = ('red','blue','green','yellow,''black')
print(colours[0]) #first color
print(colours[-1]) #last colour

colours = ('red','blue,''green')
colours[0] = 'pink'
#this will raise an error: TypeError

#check if an element exists
fruits = ['apple','banana','mango']
if 'grapes' in fruits:
    print("Grapes are in the list")
else:
    print("grapes are not in the list")
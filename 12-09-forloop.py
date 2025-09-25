num =int(input("enter an integer:"))
incremented = num + 1
decremented = num - 1

print("increment by one:", incremented)
print("decremented by one:", decremented)

#case 1
for i in range(5):
    print("in the", i+ 1, "thiteration the value of i is",i)
    print(f"in the {i + 1}thiteration the value of i is {i}")
# case 2
for i in range(4,11):
    print(i)
# case 3
for i in range(2,15,3):
    print(i)
        
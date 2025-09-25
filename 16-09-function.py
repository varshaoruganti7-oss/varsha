#FUNCTION
def greet():
    print("Welcome to python Functions!")
greet()

#positional arguements
def add(a,b):
    print("sum is:",a+b)
add(5,10)

#key arguements
def introduce(name,age):
    print(f"My name is {name} and Iam {age} years old.")
introduce(age = 20,name = "varsha")

#default arguements
def greet(name="Guest"):
    print("Hello,",name)
greet()
greet("varsha")



#scope of variables

#global variable
x = 100
def func ():
#local variable
    y = 50
    print("inside function, x = ",x) #access global
    print("inside function, y = ",y) #access local function
    print("outside function, y =",y) #accessibile#
    print(y) 
func()
    

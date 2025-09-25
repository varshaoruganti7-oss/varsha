f = open*("data.txt","r")
print(f.read()) #reads entire file
print(f.readline(5)) #read first 5 characters
f.close()
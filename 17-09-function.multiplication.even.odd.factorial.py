#multipication function
n1=int(input("enter first number"))
n2=int(input("enter second number"))
def mul_numbers(a,b):
    return a * b
result = mul_numbers(n1,n2)
print(result)

#the function should check if the number is even or odd and print:-
n=int(input("enter number"))
def is_even(num):
    if num % 2 == 0:
        print(result)

#factorial
n1=int(input("enter a number"))
def factorial(n):
    result = 1
    for i in range(1,n +1):
        result *= i
    return result
print(factorial(n1))

#function of largest_of_three(a,b,c)
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))

#reverse string(s)
str=input("enter string")
def reverse_string(s):
    return s[::-1]
print(reverse_string(str))

#vowal function
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in word:
            count += 1
    return count
print(count_vowels("programming"))


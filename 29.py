# 1st question
num1 =int(input("enter your first  number"))
num2 =int(input("enter your second number"))
def num(num1,num2):
    print("mul is :",num1*num2)
num(num1,num2)

#2nd question
num=int(input("enter your number"))
if num %2==0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")
    def number(num):
        number(num)
    
 #3rd question
fact =int(input("enter your number"))
def factorial(fact):
    f=1
    for i in range(1,fact+1):
        f*=i
    print(fact,f)
factorial(fact)


#4th question
n1=int(input("enetr your first number"))
n2=int(input("enetr your second number"))
n3=int(input("enter your third number"))
def largest_of_three(a,b,c):
    if a>b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))
    

#5th question
str=input("enetr string")
def reverse_sting(s):
    return s[::-1]
print(reverse_sting(str))

#6th question
word=input("enetr your name ")
def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count +=1
    return count
print(count_vowels(word))

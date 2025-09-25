def greet():
    print("welcome to python function!")
greet()
    #passing parameters and arguments
def greet_user(name):
    print("hello,",name)
#calling function with argument
greet_user("hero")

#function arguments types
# A position Arguments:
def add(a,b):
    print("sum is",a+b)
add(5,10)
#key word Argument 
def introduce(name,age):
    print(f"my name is {name} and I am {age} years old")
introduce (age=29,name ="hero")

#default Argument
def greet(name ="guest"):
    print("hero,",name)
greet()
greet("ram")

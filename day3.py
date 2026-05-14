def welcome():
    print("Welcome to the Python programming world!")   
welcome()

def say_hello():
    print("Hello, World!") 
say_hello()

def multiply(a,b):
    return  a * b
result = multiply(3, 4)
print(result)


def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
print(is_even(10))
print(is_even(7))

if True:
    print("This is true!")
else:
    print("This is false!")     
    

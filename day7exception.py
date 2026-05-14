try:
    age = int(input("Enter your age: "))
    print(100/age)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.") 
except ValueError:
    print("Error: Invalid input. Please enter a valid integer for age.")    
finally:
    print("This block will always execute, regardless of exceptions.")  
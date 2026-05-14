numbers = [3,5,6,8,9]
for num in numbers:
    if num % 2 == 0:
        print(str(num) + " is even.")
    else:
        print(f"{num} is odd.")

ages = {25,  35, 40,30,55}
print(ages)
  
for age in ages:
    print(f"{age} years old.")  

marks = {"Alice": 85, "Bob": 90, "Charlie": 78}
marks["David"] = 92
marks["Alice"] = 88
for name, mark in marks.items():
    print(f"{name} scored {mark} marks.") 

rolenumbers = (101, 102, 103, 104, 105, 105)  
#rolenumbers[2] = 88
for roll in rolenumbers:
    print(f"Roll number: {roll}")   
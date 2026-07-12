
file = open("test.txt", "r")
content = file.read()
print(content)
file.close()
file = open("test.txt", "a")
file.write("This is a new line.\n")
file = open("test.txt", "r")
content = file.read()
print(content)
""" 
print("=========================\n")
with open("test.txt", "r") as file:
    content = file.read()
    print(content)

print("=========================\n")
with open("test.txt", "r") as file:
    for line in file:
        print(line.strip()) """
from pathlib import Path

file = Path("dummy.txt")
file.touch()
file.write_text("This is a dummy file.\n")
content = file.read_text()
print(content)

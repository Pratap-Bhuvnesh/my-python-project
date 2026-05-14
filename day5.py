
#file = open("test.txt", "r")
#content = file.read()
#print(content)
#file = open("test.txt", "a")
#file.write("This is a new line.\n")
#file = open("test.txt", "r")
#content = file.read()
#print(content)
#file.close()

with open("test.txt", "r") as file:
    content = file.read()
    print(content)

print("=========================\n")
with open("test.txt", "r") as file:
    for line in file:
        print(line.strip())
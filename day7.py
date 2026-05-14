class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "I am an animal."
    
class Dog(Animal):
    def speak(self):
        return "Woof!"  
    
# Example usage
animal = Animal("Generic")
dog = Dog("Buddy")

print(f"{animal.name} says: {animal.speak()}")
print(f"{dog.name} says: {dog.speak()}")
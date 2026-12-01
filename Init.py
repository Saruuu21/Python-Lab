class Dog:
    species = "Canine"

    def __init__(self, name, age):
        self.name = name
        self.age = age

my_dog = Dog("Buddy", 5)
print(f"My dog's name is {my_dog.name} and he is {my_dog.age} years old.")

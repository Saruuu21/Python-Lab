class Dog:
    species = "Canine"

    def __init__(self, name, age):
        self.name = name
        self.age = age
        print(f"{self.name} has been created.")

    def __del__(self):
        print(f"{self.name} is being deleted.")

my_dog = Dog("Buddy", 5)
del my_dog

class Car:
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        print(f"The {self.brand} is now driving.")

    def start_car(self):
        print(f"Starting the {self.brand}...")
        self.drive()  # Calling the drive method from inside the class

my_car = Car("Toyota")
my_car.start_car()

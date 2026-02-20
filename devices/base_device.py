class Base_Device():
    def __init__(self, name, brand, owner):
        self.name = name
        self.brand = brand
        self.owner = owner

    def describe(self):
        print(f"The {self.brand} {self.name} is owned by {self.owner}")   
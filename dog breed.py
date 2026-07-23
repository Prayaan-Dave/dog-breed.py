class Dog:
    animal = "mammal"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

    def display_details(self):
        print(f"This dog is a {self.animal}.")
        print(f"Breed: {self.breed}")
        print(f"Colour: {self.colour}\n")

dog1 = Dog("Golden Retriever", "golden")
dog2 = Dog("Poodle", "white")

print("Dog 1 Details:")
dog1.display_details()

print("Dog 2 Details:")
dog2.display_details()
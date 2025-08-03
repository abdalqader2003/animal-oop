class Animal:
    def __init__(self, name, species):
        self.name = name
        self.__species = species

    def speak(self):
        print(f"{self.name} makes a sound.")

    def get_species(self):
        return self.__species

class Lion(Animal):
    def speak(self):
        print(f"{self.name} says: Roar 🦁")

class Parrot(Animal):
    def speak(self):
        print(f"{self.name} says: Squawk 🦜")

class Snake(Animal):
    def speak(self):
        print(f"{self.name} says: Hiss 🐍")

def animal_talk(animal):
    animal.speak()
    print(f"Species: {animal.get_species()}")
    print("-" * 30)

lion = Lion("Simba", "Mammal")
parrot = Parrot("Polly", "Bird")
snake = Snake("Nagini", "Reptile")

animal_talk(lion)
animal_talk(parrot)
animal_talk(snake)

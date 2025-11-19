class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")

class Cat(Animal):
    def sound(self):
        print("Meow")

def make_sound(animal):
    animal.sound()

d = Dog()
c = Cat()
make_sound(d)  # Bark
make_sound(c)  # Meow

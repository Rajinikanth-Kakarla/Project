# Q91. Demonstrate inheritance by extending a base class.

class Animal:
    def speak(self):
        return "Animal makes a sound"


class Dog(Animal):
    def speak(self):
        return "Dog barks"


if __name__ == "__main__":
    animal = Animal()
    dog = Dog()
    print(animal.speak())
    print(dog.speak())


# Output:
# Animal makes a sound
# Dog barks

class Animal:
    def eat(self):
        print("Animal always eats food")
    
class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Cat(Dog):
    def meow(self):
        print("Cat meows")

# ---------------- MAIN ----------------
obj = Cat()
obj.eat()   # Inherited from Animal
obj.bark()  # Inherited from Dog
obj.meow()  # Defined in Cat

class Animal:

    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):

    def sound(self):
        super().sound()
        print("Dog barks")


d = Dog()
d.sound()

#Ab maan lo Dog apna method bhi chalana chahta hai aur Parent ka method bhi to super( )use hot ahai
#Animal makes a sound
#Dog barks
# super sbse phle parent class ko check karta hai

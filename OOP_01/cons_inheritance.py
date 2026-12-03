class Animal:
    def __init__(self):
        print("Animal Constructor")
class Dog(Animal):
    pass
d = Dog()
#Animal Constructor parent ka use kiya



class Animal:

    def __init__(self):
        print("Animal Constructor")


class Dog(Animal):

    def __init__(self):
        print("Dog Constructor")


d = Dog()
#apna use kiya


class Animal:

    def __init__(self):
        print("Animal Constructor")


class Dog(Animal):

    def __init__(self):
        super().__init__()
        print("Dog Constructor")


d = Dog()
#Animal Constructor
#Dog Constructor
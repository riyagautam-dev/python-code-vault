class Father:

    def bike(self):
        print("Father's Bike")


class Mother:

    def jewellery(self):
        print("Mother's Jewellery")


class Child(Father, Mother):
    pass


c = Child()

c.bike()
c.jewellery()

#####################################################3333
class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())#Method Resolution Order
#[<class '__main__.D'>,
 #<class '__main__.B'>,
 #<class '__main__.C'>,
 #<class '__main__.A'>,
 #<class 'object'>]
 #ye list  btati hai ki paython kis order me search krega
 #we can solve th eproblem by using mro
class Car:
    def __init__(self,brand,model):
        self.brand= brand # self.barnd use hota hai apen hi andr ki cheeze use kren ke liye
        self.model=model

        
    def  full_name(self):
        return f"{self.brand} {self.model}"


        #__init is woek as a constructor
my_car=Car("human","riya") #my_car object hai 
print(my_car.brand) 
print(my_car.model)
print(my_car.full_name())
  


my_new_car=Car("tata","safari")
print(my_new_car.model)

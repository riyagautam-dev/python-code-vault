class Car:
    def __init__(self,brand,model):
        self.brand= brand # self.barnd use hota hai apen hi andr ki cheeze use kren ke liye
    
        self.model=model

        #__init is woek as a constructor
my_car=Car("human","riya") #my_car object hai 
print(my_car.brand) 
print(my_car.model)  


my_new_car=Car("tata","safari")
print(my_new_car.model)


#Python me bhi jab object banta hai, tab kuch initial setup automatically hota hai. Us initial setup ke liye __init__() use hota hai.
#self usi object ka reference (address) hai jo abhi bana hai.
#Constructor ke andar jo bhi variable self. ke saath banta hai, usse instance variable kehte hain.
# self hmesha method ke sath ata hai funtionn ke saaath nhi aata hai 

#Constructor (__init__)	                        Method
#Object bante hi automatically chalta hai.      Hume khud call karna padta hai.
#Initialization ke liye use hota hai.	        Kaam karwane ke liye use hota hai.
#Sirf __init__ naam hota hai.	                Koi bhi naam ho sakta hai.












#self koi fixed object nahi hota.
#self hamesha us object ko refer karta hai jis object se method call hua hai.


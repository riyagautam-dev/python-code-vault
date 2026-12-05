class Car:
    def start(self):
        print("car can start")
    def stop(self) :
        print("car can stop")   

class ElectricCar(Car):
    def batter_size(self):
        print("bettery size must be 4")  
d=ElectricCar()
d.start()
d.stop()
#ElectricCar.start(d)
#ElectricCar.stop(d)

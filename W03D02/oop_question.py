# Question:- Create a class Vehicle with a method start() that prints
# "Vehicle starting", and a class Car that inherits from Vehicle and overrides
# start() to print "Car engine started".
# Create a Car object and call start(), then update Car.start() to also
# call the parent's version using super().

class Vehicle:
    def start(self):
        print('Vehicle Starting')


class Car(Vehicle):
    def start(self):
        super().start()
        print("Car engine started")


suzuki_car = Car()
suzuki_car.start()

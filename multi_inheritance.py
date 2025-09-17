
class Vehicle:
    def __init__(self, name , price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f'{self.name} {self.price}'
        

class Bus(Vehicle):
    def __init__(self, name, price , seat ):
        self.seat = seat
        super().__init__(name, price)
    def __repr__(self):
        return super().__repr__()


class Track(Vehicle):
    def __init__(self, name, price, weight):
        self.weight = weight
        super().__init__(name, price) 

    def __repr__(self):
        return super().__repr__()

class MIniTrack(Vehicle):
    def __init__(self, name, price, Weight ):
        self.Weith = Weight
        super().__init__(name, price)


class Ac_bus(Bus):
    def __init__(self, name, price, seat, temperature):
        self.temperature = temperature
        super().__init__(name, price, seat)

    def __repr__(self):
        print (f'{self.temperature}')
        return super().__repr__()

green_line = Ac_bus('green_line' , 2300 , 'A1' , 22)

print(green_line)
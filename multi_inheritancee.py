class Gedget:
    def __init__(self, brand, Price , Color , Ram , Hdd):
        self.brand = brand
        self.Price = Price
        self.Color = Color
        self.Ram = Ram
        self.Hdd = Hdd
    def run(self):
        return f'This is Barnd Name : {self.brand}'
    
    def __repr__(self):
        return f"Brand name {self.brand}"
        



class Computer():
    def __init__(self, Memory , SSD):
        self.Memory = Memory
        self.SSD = SSD
    def coding(self):
        return f'Coding Finish'
    


class Phone(Gedget):
    def __init__(self,brand , Price , Color , Ram , HDD ,dual_sim):
        self.dual_sim = dual_sim

        super().__init__(brand , Price , Color , Ram , HDD, )
        

    def Phone_call(self, number, text):
        return f"Sending SMS TP : {number} With : {text}"
    
    def __repr__(self):
        return f'phone : {self.brand} {self.Price} {self.dual_sim}'



class Camera:
    def __init__(self, pixel):
        self.pixel = pixel

    def change_lens(self):
        pass
    def __reduce__(self):
        pass



my_phone = Phone("iphone" , 120000 , 8 , 256 , 'Yes', True)

print(my_phone.brand)
print(my_phone)


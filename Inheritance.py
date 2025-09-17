class laptop:
    def __init__(self, brand , price , color , memory):
        self.brand = brand
        self.price = price
        self.color = color
        self.memory = memory

    def run(self):
        return F'Runing Laptop: {self.brand}'
    
    def coding(self):
        return f'Learning Python and Praticing'
    
class Phone:
    def __init__(self, brand, price, dual_sim):
        self.brand = brand
        self.price = price
        self.dual_sim = dual_sim

    def call(self, number , text):
        return f'This Is number {number} text {text}'

class Camera:
    def __init__(self, brand, price , color , pixel):
        self.brand = brand
        self.price = price
        self.color = color
        self.pixel = pixel
    def run(self):
        pass

    def change_lens(self):
        pass
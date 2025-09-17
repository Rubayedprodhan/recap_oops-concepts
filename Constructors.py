class Phone:
    country = 'Bangladesh'
    def __init__(self,owner, brand , price):
        self.owner = owner
        self.brand = brand
        self.price = price

my_phone = Phone("Rubayed", 'Oppo' , 16500)
print(my_phone.owner, my_phone.brand, my_phone.price)

my_phone1 = Phone("Rubayed Prodhan", 'Oppo' , 9000)
print(my_phone1.owner, my_phone1.brand, my_phone1.price)

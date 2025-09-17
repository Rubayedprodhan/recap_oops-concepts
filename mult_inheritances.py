class Family:
    def __init__(self, address):
        self.address = address


class School:
    def __init__(self, id, level):
        self.id = id
        self.level = level


class Sports:
    def __init__(self, game):
        self.game = game


class Student(Family, School, Sports):
    def __init__(self, address, id, level, game):
       
        Family.__init__(self, address)
        School.__init__(self, id, level)
        Sports.__init__(self, game)

    def show_info(self):
        print(f"Address: {self.address}")
        print(f"School ID: {self.id}, Level: {self.level}")
        print(f"Game: {self.game}")



student1 = Student("Dhaka", 101, "High School", "Football")
student1.show_info()
 
                
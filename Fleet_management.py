class Company:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.bus = []
        self.routes = []
        self.drivers = []
        self.counters = []
        self.managers = []
        self.supervisors = []
        self.fares = []

    def add_driver(self, driver):
        self.drivers.append(driver)

    def add_counter(self, counter):
        self.counters.append(counter)


class Driver:
    def __init__(self, name, license_no, age):
        self.name = name
        self.licence = license_no
        self.age = age


class Counter:
    def __init__(self, start, destination):
        self.start = start
        self.destination = destination


class Passenger:
    def __init__(self, name, age, gender, ticket_no=None, seat_no=None):
        self.name = name
        self.age = age
        self.gender = gender
        self.ticket_no = ticket_no
        self.seat_no = seat_no

    def book_ticket(self, ticket_no, seat_no):
        self.ticket_no = ticket_no
        self.seat_no = seat_no

    def passenger_info(self):
        return f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}, Ticket: {self.ticket_no}, Seat: {self.seat_no}"



company = Company("Green Line", "Dhaka")


d1 = Driver("Hasan", "LIC12345", 35)
company.add_driver(d1)


c1 = Counter("Dhaka", "Chittagong")
company.add_counter(c1)


p1 = Passenger("Rubayed", 23, "Male")
p1.book_ticket("T1001", "A1")

print(p1.passenger_info())

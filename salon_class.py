class SalonCustomer:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.visits = 0
        self.total_spent = 0

    def add_visit(self, amount):
        self.visits += 1
        self.total_spent += amount

    def show(self):
        print(f"{self.name} | {self.phone} | visits: {self.visits} | spent: Rs {self.total_spent}")

    def is_regular(self):
        return self.visits>=3


c1 = SalonCustomer("Rahul", "9704126330")
c2 = SalonCustomer("Priya", "8897028885")

c1.add_visit(250)
c1.add_visit(400)
c2.add_visit(300)
c1.show()
c2.show()
print(f"{c1.name} regular? {c1.is_regular()}")
print(f"{c2.name} regular? {c2.is_regular()}")
c2.add_visit(200)
c2.add_visit(200)
print(f"{c2.name} regular? {c2.is_regular()}")

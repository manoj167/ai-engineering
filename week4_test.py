class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {}
        self.orders = []

    def add_item(self, item, price):
        self.menu[item] = price

    def order(self, item):
        if item not in self.menu:
            print(f"{item} is not on the menu")
        else:
            self.orders.append(item)
            return self.menu[item]

    def total(self):
        total_price = 0
        for item in self.orders:
            total_price += self.menu[item]
        return total_price

r1 = Restaurant("Annapurna mess")
r1.add_item("dosa", 40)
r1.add_item("idli", 30)
r1.add_item("tea", 10)
r1.order("dosa")
r1.order("tea")
r1.order("biryani")
r1.order("dosa")
print(r1.total())        
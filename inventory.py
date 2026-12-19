class Inventory:
    def __init__(self, shop_name):
        self.shop_name = shop_name
        self.items = {}

    def add_item(self, name, qty):
        if name in self.items:
            self.items[name] += qty
            print(f"{name} already exists, new qty : {self.items[name]}")
        else:
            self.items[name] = qty
            print(f"Added {name} : {qty}")

    def show(self):
        print(self.shop_name)
        for item, qty in self.items.items():
            print(f"{item} : {qty}")

    def sell(self, name, qty):
        if name not in self.items:
            print(f"Sorry, {name} not available")
        elif self.items[name] < qty:
            print(f"Only {self.items[name]} left, can't sell {qty}")
        else:
            self.items[name] -= qty
            print(f"reduced stock, Sold {qty} {name}, left: {self.items[name]}")

    def low_stock(self, limit=5):
        lowStock = []
        for item in self.items.keys():
            if self.items[item] < limit:
                lowStock.append(item)
        return lowStock



shop1 = Inventory("Durga Rice Mill")
shop1.add_item("rice", 5)
shop1.add_item("sugar", 3)
shop1.add_item("oil", 7)
shop1.add_item("rice", 5)
shop1.sell("oil", 4)
shop1.sell("sugar", 10)
shop1.sell("salt", 1)
print(shop1.low_stock())
print(shop1.low_stock(11))
shop1.show()


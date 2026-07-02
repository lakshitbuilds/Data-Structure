class ConveyorBelt:
    def __init__(self):
        self.slots = [None] * 8

    def add_product(self, index, product):
        if 0 <= index < 8:
            self.slots[index] = product
            print("Product Added")
        else:
            print("Invalid Slot")

    def check_slot(self, index):
        if 0 <= index < 8:
            print("Slot", index, ":", self.slots[index])
        else:
            print("Invalid Slot")

    def find_product(self, product):
        if product in self.slots:
            print(product, "found at slot", self.slots.index(product))
        else:
            print("Product Not Found")

    def update_slot(self, index, product):
        if 0 <= index < 8:
            self.slots[index] = product
            print("Slot Updated")
        else:
            print("Invalid Slot")

    def is_full(self):
        if None not in self.slots:
            print("Belt is Full")
        else:
            print("Belt is Not Full")


belt = ConveyorBelt()

belt.add_product(0, "Laptop")
belt.add_product(1, "Phone")
belt.add_product(2, "Watch")

belt.check_slot(1)
belt.find_product("Phone")
belt.update_slot(1, "Tablet")
belt.check_slot(1)
belt.is_full()
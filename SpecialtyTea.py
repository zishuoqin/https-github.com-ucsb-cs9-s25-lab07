from Tea import Tea

class SpecialtyTea(Tea):
    def __init__(self, size, name):
        super().__init__(size)
        self.name = name
        if self.size == "S":
            price = 12.00
        elif self.size == "M":
            price = 16.00
        elif self.size == "L":
            price = 20.00
        else:
            price = 0.0
        self.setPrice(price)

    def getTeaDetails(self):
        s = "SPECIALTY TEA\n"
        s += f"Size: {self.getSize()}\n"
        s += f"Name: {self.name}\n"
        s += f"Price: ${self.getPrice():.2f}\n"
        return s

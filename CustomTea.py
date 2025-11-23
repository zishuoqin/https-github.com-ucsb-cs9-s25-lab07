from Tea import Tea

class CustomTea(Tea):
    def __init__(self, size, base):
        super().__init__(size)
        self.base = base
        self.flavors = []
        if self.size == "S":
            base_price = 10.00
        elif self.size == "M":
            base_price = 15.00
        elif self.size == "L":
            base_price = 20.00
        else:
            base_price = 0.0
        self.setPrice(base_price)

    def setBase(self, base):
        self.base = base

    def getBase(self):
        return self.base

    def addFlavor(self, flavor):
        self.flavors.append(flavor)
        if self.size == "S":
            inc = 0.25
        elif self.size == "M":
            inc = 0.50
        elif self.size == "L":
            inc = 0.75
        else:
            inc = 0.0
        self.setPrice(self.getPrice() + inc)

    def getTeaDetails(self):
        s = "CUSTOM TEA\n"
        s += f"Size: {self.getSize()}\n"
        s += f"Base: {self.getBase()}\n"
        s += "Flavors:\n"
        for f in self.flavors:
            s += f"\t+ {f}\n"
        s += f"Price: ${self.getPrice():.2f}\n"
        return s

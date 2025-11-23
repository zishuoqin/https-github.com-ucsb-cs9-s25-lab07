from CustomTea import CustomTea
from SpecialtyTea import SpecialtyTea

class TeaOrder:
    def __init__(self, distance):
        self.teas = []
        self.distance = distance

    def addTea(self, tea):
        self.teas.append(tea)

    def getOrderDescription(self):
        s = "******\n"
        s += f"Shipping Distance: {self.distance} miles\n"
        total = 0.0
        for t in self.teas:
            s += t.getTeaDetails()
            total += t.getPrice()
            s += "\n----\n"
        s += f"TOTAL ORDER PRICE: ${total:.2f}\n"
        s += "******\n"
        return s

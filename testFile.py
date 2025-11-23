import pytest
from Tea import Tea
from CustomTea import CustomTea
from SpecialtyTea import SpecialtyTea
from TeaOrder import TeaOrder
from OrderQueue import OrderQueue, QueueEmptyException

def test_basic_tea():
    t = Tea("M")
    assert t.getSize() == "M"
    assert t.getPrice() == 0.0

def test_custom_no_flavors():
    c = CustomTea("S", "Oolong")
    assert c.getPrice() == 10.00

def test_custom_flavors():
    c = CustomTea("L", "Green")
    c.addFlavor("peach")
    c.addFlavor("jasmine")
    assert c.getPrice() == 21.50

def test_specialty():
    s = SpecialtyTea("S", "Earl Grey")
    assert s.getPrice() == 12.00

def test_orderqueue():
    o1 = TeaOrder(100)
    o2 = TeaOrder(300)
    o3 = TeaOrder(200)
    q = OrderQueue()
    q.addOrder(o1)
    q.addOrder(o2)
    q.addOrder(o3)
    assert "300 miles" in q.processNextOrder()
    assert "200 miles" in q.processNextOrder()
    assert "100 miles" in q.processNextOrder()
    with pytest.raises(QueueEmptyException):
        q.processNextOrder()

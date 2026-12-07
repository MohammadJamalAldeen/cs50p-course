import pytest
from jar import Jar


def test_init():
    jar = Jar(capacity=15,size=3)
    assert jar.size == 3
    assert jar.capacity == 15

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(capacity=20)
    assert jar.deposit(2) == 2
    assert jar.deposit(2) == 4
    assert jar.deposit(16) == 20
    with pytest.raises(ValueError):
        jar.deposit(1)



def test_withdraw():
    jar = Jar(capacity=20 , size = 10)
    assert jar.withdraw(10) == 0
    with pytest.raises(ValueError):
        jar.withdraw(20)


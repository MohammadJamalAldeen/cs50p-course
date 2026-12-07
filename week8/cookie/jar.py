class Jar:
    def __init__(self, capacity=12, size=0):
        self.capacity = capacity
        self.size = size

    def __str__(self):
        n = int(self.size)
        n = n * "🍪"
        return n

    def deposit(self, n):
        if n + self.size > self.capacity:
            raise ValueError
        else:
            self.size = n + self.size
        return self.size

    def withdraw(self, n):
        if n > self.size:
            raise ValueError
        else:
            self.size = self.size - n
        return self.size

    @property
    def capacity(self):
        return self._capacity

    @capacity.setter
    def capacity(self, number):
        if number < 0:
            raise ValueError
        else:
            self._capacity = number

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, number):
        self._size = number
ls
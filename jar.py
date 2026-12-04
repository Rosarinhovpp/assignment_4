class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("A capacidade não pode ser negativa.")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        return "🍪" * self._size

    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError("O jarro não tem capacidade para tantos biscoitos.")
        self._size += n

    def withdraw(self, n):
        if self._size - n < 0:
            raise ValueError("Não há tantos biscoitos no jarro para retirar.")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size

from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, name, contact):
        self._name = name
        self._contact = contact

    @abstractmethod
    def get_details(self):
        pass
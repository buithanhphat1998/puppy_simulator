from abc import ABC, abstractmethod

class PuppyState(ABC):
    @abstractmethod
    def play(self, puppy):
        pass
    @abstractmethod
    def feed(self, puppy):
        pass
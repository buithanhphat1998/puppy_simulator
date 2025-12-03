from abc import ABC, abstractmethod

class PuppyState(ABC):
    @abstractmethod
    def play(self, puppy):
        """
        Defines the behavior when the puppy is in this state and is asked to play.
        Args:
            puppy: The Puppy instance that is in this state.
        Returns:
            str: A message describing the puppy's reaction to playing.
        """
        pass
    @abstractmethod
    def feed(self, puppy):
        """
        Defines the behavior when the puppy is in this state and is fed.
        Args:
            puppy: The Puppy instance that is in this state.
        Returns:
            str: A message describing the puppy's reaction to being fed.
        """
        pass
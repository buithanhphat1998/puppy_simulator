from puppy_state import PuppyState
from state_eat import StateEat

class StateAsleep(PuppyState):
    """
    Represents the 'asleep' state of the puppy.
    In this state, the puppy is not active and has specific behaviors
    when interacted with (fed or played with).
    """
    def feed(self, puppy):
        """
        Handles the behavior when the puppy is fed while asleep.
        The puppy wakes up and transitions to the 'eating' state.

        Args:
            puppy: The Puppy instance in the 'asleep' state.

        Returns:
            str: A message describing the puppy's reaction to being fed.
        """
        puppy.change_state(StateEat())
        return "The puppy wakes up and comes running to eat."
    
    def play(self, puppy):
        """
        Handles the behavior when an attempt is made to play with the puppy while asleep.
        The puppy remains asleep and does not want to play.

        Args:
            puppy: The Puppy instance in the 'asleep' state.

        Returns:
            str: A message indicating the puppy's lack of interest in playing.
        """
        return "The puppy is asleep. It doesn't want to play right now."
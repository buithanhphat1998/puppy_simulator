from puppy_state import PuppyState
from state_play import StatePlay
class StateEat(PuppyState):
    """
    Represents the 'eating' state of the puppy.
    In this state, the puppy is actively eating and has specific behaviors
    when interacted with (fed or played with).
    """
    def feed(self, puppy):
        """
        Handles the behavior when the puppy is fed while eating.
        The puppy continues eating, and if it is fed three times, it transitions
        to the 'asleep' state due to overeating.

        Args:
            puppy: The Puppy instance in the 'eating' state.

        Returns:
            str: A message describing the puppy's reaction to being fed.
        """
        print("The puppy continues to eat as you add another scoop of kibble to its bowl.")
        if(puppy.feeds == 3): # transitioning to the StateAsleep state when the puppy is fed three times.
            from state_asleep import StateAsleep
            puppy.change_state(StateAsleep())
            puppy.reset()
            return "The puppy ate so much it fell asleep!"
        return ""
    def play(self, puppy):
        """
        Handles the behavior when an attempt is made to play with the puppy while eating.
        The puppy stops eating and transitions to the 'playing' state.

        Args:
            puppy: The Puppy instance in the 'eating' state.

        Returns:
            str: A message describing the puppy's reaction to playing.
        """
        puppy.change_state(StatePlay())
        return "The puppy looks up from its food and chases the ball you threw."
from puppy_state import PuppyState
class StatePlay(PuppyState):
    """
    Represents the 'playing' state of the puppy.
    In this state, the puppy is actively playing and has specific behaviors
    when interacted with (fed or played with).
    """
    def feed(self, puppy):
        """
        Handles the behavior when an attempt is made to feed the puppy while playing.
        The puppy is too distracted by playing to eat.

        Args:
            puppy: The Puppy instance in the 'playing' state.

        Returns:
            str: A message indicating the puppy's lack of interest in eating.
        """
        return "The puppy is too busy playing with the ball to eat right now."
    
    def play(self, puppy):
        """
        Handles the behavior when the puppy is played with while already playing.
        The puppy continues playing, and if it plays three times, it transitions
        to the 'asleep' state due to exhaustion.

        Args:
            puppy: The Puppy instance in the 'playing' state.

        Returns:
            str: A message describing the puppy's reaction to playing.
        """
        print("You throw the ball again and the puppy excitedly chases it.")
        if(puppy.plays == 3): # transitioning to the StateAsleep state when the puppy plays three times
            from state_asleep import StateAsleep
            puppy.change_state(StateAsleep())
            puppy.reset()
            return "The puppy played so much it fell asleep!"
        return f""
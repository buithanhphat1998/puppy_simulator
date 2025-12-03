from state_asleep import StateAsleep
class Puppy:
    """
    Represents a puppy that can be in different states (asleep, eating, playing).
    Tracks the number of times it has been fed or played with.
    Uses the State pattern to delegate behavior based on current state.
    Attributes: 
        _feeds (int): Number of times the puppy has been fed.
        _plays (int): Number of times the puppy has played.
        _states: Current state object (StateAsleep, StateEat, StatePlay).
    """
    def __init__(self):
        # Initialize feed/play counters and set initial state to asleep
        self._feeds = 0
        self._plays = 0
        self._states = StateAsleep()
    @property
    def feeds(self):
        """Returns the number of times the puppy has been fed."""
        return self._feeds
    
    @property
    def plays(self):
        """Returns the number of times the puppy has played."""
        return self._plays
        
    def change_state(self, new_state):
        """
        Changes the puppy's current state.
        Args:
            new_state: The new state object to transition to.
        """
        self._states = new_state

    def throw_ball(self):
        """
        Simulates playing with the puppy.
        Increments play counter and delegates behavior to current state.
        Returns:
            str: Response from the puppy based on its state.
        """
        self.inc_play()
        return self._states.play(self)
    
    def give_food(self):
        """
        Simulates feeding the puppy.
        Increments feed counter and delegates behavior to current state.
        Returns:
            str: Response from the puppy based on its state.
        """
        self.inc_feed()
        return self._states.feed(self)
    
    def inc_feed(self):
        """Increments the feed counter by 1."""
        self._feeds += 1

    def inc_play(self):
        """Increments the play counter by 1."""
        self._plays += 1
    
    def reset(self):
        """Resets the feed and play counters to zero."""
        self._feeds = 0
        self._plays = 0
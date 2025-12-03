from state_asleep import StateAsleep
class Puppy:
    """Attributes: 
    <<get>> _feeds: int
    <<get>> _plays: int"""
    def __init__(self):
        self._feeds = 0
        self._plays = 0
        self._states = StateAsleep()
    @property
    def feeds(self):
        return self._feeds
    
    @property
    def plays(self):
        return self._plays
        
    def change_state(self, new_state):
        self._states = new_state

    def throw_ball(self):
        self.inc_play()
        return self._states.play(self)
    
    def give_food(self):
        self.inc_feed()
        return self._states.feed(self)
    
    def inc_feed(self):
        self._feeds += 1

    def inc_play(self):
        self._plays += 1
    
    def reset(self):
        self._feeds = 0
        self._plays = 0
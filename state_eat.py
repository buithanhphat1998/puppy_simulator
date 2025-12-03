from puppy_state import PuppyState
from state_play import StatePlay
class StateEat(PuppyState):
    def feed(self, puppy):
        print("The puppy continues to eat as you add another scoop of kibble to its bowl.")
        if(puppy.feeds == 3):
            from state_asleep import StateAsleep
            puppy.change_state(StateAsleep())
            puppy.reset()
            return "The puppy ate so much it fell asleep!"
        return ""
    def play(self, puppy):
        puppy.change_state(StatePlay())
        return "The puppy looks up from its food and chases the ball you threw."
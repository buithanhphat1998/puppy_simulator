from puppy_state import PuppyState


class StatePlay(PuppyState):
    def feed(self, puppy):
        return "The puppy is too busy playing with the ball to eat right now."
    
    def play(self, puppy):
        print("You throw the ball again and the puppy excitedly chases it.")
        if(puppy.plays == 3):
            from state_asleep import StateAsleep
            puppy.change_state(StateAsleep())
            puppy.reset()
            return "The puppy played so much it fell asleep!"
        return f""
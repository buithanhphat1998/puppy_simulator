""" CECS 277 – Lab 6 – Class Relationships
12/3/2025
    Group 4
    Student 1: Thanh Phat Bui
    Student 2: Ha Gia Bao Hoang
Description: Puppy Simulator: Using the State pattern, create a puppy simulator program that has two basic functions: to feed or
play with the puppy. The puppy will react differently to these functions based on which state it
is currently in. The puppy has three possible states: asleep, eating, or playing."""
from puppy import Puppy
import check_input
def main():
    print("-Puppy Simulator-")
    print("Congratulations on your new puppy!")
    # Create a new Puppy instance
    buddy = Puppy()

    # Main loop
    while True: 
        # Display menu options
        print("What would you like to do?")
        print("1. Feed the puppy")
        print("2. Play with the puppy")
        print("3. Quit")
        # Get user input and handle the selected option
        match check_input.get_int_range("Enter choice: ",1,3):
            case 3: 
                # Exit the program
                return
            case 1:
                # Feed the puppy and display its reaction             
                print(buddy.give_food())
            case 2: 
                # Play with the puppy and display its reaction
                print(buddy.throw_ball())

if __name__ == "__main__":
    main()
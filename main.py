from puppy import Puppy
import check_input
def main():
    print("-Puppy Simulator-")
    print("Congratulations on your new puppy!")
    buddy = Puppy()
    while True: 
        print("What would you like to do?")
        print("1. Feed the puppy")
        print("2. Play with the puppy")
        print("3. Quit")
        match check_input.get_int_range("Enter choice: ",1,3):
            case 3: 
                return
            case 1: 
                print(buddy.give_food())
            case 2: 
                print(buddy.throw_ball())

if __name__ == "__main__":
    main()
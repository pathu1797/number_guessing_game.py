import random
import time

def start_game():  
    print("🎯 Welcome to the Number Guessing Game!")
    print("Pick your poison (difficulty):")
    print("1. Easy (1-50, 10 tries)")
    print("2. Medium (1-100, 7 tries)")
    print("3. Hard (1-200, 5 tries)")
    
    # probably should validate better, but this works for now
    diff_choice = input("Enter 1, 2, or 3: ").strip()
    
    if diff_choice == "1":
        upper_limit, tries_left = 50, 10
    elif diff_choice == "2":
        upper_limit, tries_left = 100, 7
    elif diff_choice == "3":
        upper_limit, tries_left = 200, 5
    else:
        print("Hmm, not a valid option... let's just call it Medium.")
        upper_limit, tries_left = 100, 7
    
    # Random number setup
    secret_num = random.randint(1, upper_limit)
    attempt_num = 1   # starting from 1 feels easier to reason about
    
    print(f"\nOkay, I've picked a number between 1 and {upper_limit}.")
    print(f"You get {tries_left} attempts. Let's see how this goes...\n")
    time.sleep(1)  # little pause, no real purpose

    # main guessing loop
    while tries_left > 0:
        try:
            guess = int(input(f"Attempt {attempt_num}: What's your guess? "))
        except ValueError:
            print("That wasn't even a number 😅")
            continue  # don't burn an attempt for nonsense input
        
        if guess < secret_num:
            print("🔽 Too low!")
        elif guess > secret_num:
            print("🔼 Too high!")
        else:
            print(f"🎉 Nailed it! The number was {secret_num}.")
            print(f"You got it in {attempt_num} tries.")
            return True
        
        # update counters
        attempt_num += 1
        tries_left -= 1
    
    # ran out of tries
    print(f"\n💀 No more guesses left. The number was {secret_num}. Better luck next time.")
    return False


# run the loop
if __name__ == "__main__":
    score = 0
    # I could use while True but sometimes I forget to break, so...
    keep_playing = True  

    while keep_playing:
        if start_game():
            score += 1
        print(f"⭐ Current Score: {score}")
        
        again = input("\nWanna play again? (y/n): ").lower().strip()
        if again != "y":
            keep_playing = False
            print("\nThanks for playing! Final Score:", score)
        # else it just loops again

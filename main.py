# Project 03: Neuro-Focus Timer
# A utility to track study sessions and focus efficiency

import time

def start_session(minutes):
    seconds = minutes * 60
    print(f"\nFocus Session Started for {minutes} minutes...")
    
    # We use a simple loop to simulate time passing
    # In a beginner level, we won't use complex threading
    time.sleep(2) # Simulating the session for the demo
    
    print("\n--- Session Complete ---")
    print(f"Goal Reached: {minutes} minutes of deep work.")
    
    # Logic: Calculate 'Focus Score' based on session length
    score = "High" if minutes >= 45 else "Medium"
    print(f"Focus Quality: {score}")

def main():
    print("--- Neuro-Focus Timer v1.0 ---")
    print("Plan your work. Execute your logic.")
    
    try:
        task = input("What are you working on? ")
        duration = int(input("Enter session duration (minutes): "))
        
        start_session(duration)
        
        # Saving the log in a simple way
        with open("focus_log.txt", "a") as file:
            file.write(f"Task: {task} | Duration: {duration} min\n")
        print("\nSession saved to focus_log.txt")
        
    except ValueError:
        print("Error: Please enter a valid number for minutes.")

if __name__ == "__main__":
    main()
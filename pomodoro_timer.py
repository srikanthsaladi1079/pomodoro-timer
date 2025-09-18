#Import Libraries        
import time
import os
import argparse
import platform

#Sound 
def beep():
    """Simple cross-platform beep"""
    if platform.system() == 'windows':
        import winsound
        winsound.Beep(1000, 500)
    
    else:
        print("\a") #Terminal beep on Unix-like systems 
    
#Countdown
def countdown(minutes, label):
    total_seconds = minutes * 60
    while total_seconds > 0:
        mins, secs = divmod(total_seconds, 60)
        timer = f"{label}: {mins:02d}: {secs:02d}"
        print(timer, end="\r")
        time.sleep(1)
        total_seconds -= 1
    print(f"{label} ended {' ' * 20}")
    beep()
    
#Start Pomodoro
def start_pomodoro(cycles=4, work=25, short_break=5, long_break=15):
    for i in range(1, cycles + 1):
        print(f"\n🍅 Pomodoro {i} of {cycles}")
        countdown(work, "Work")
        
        if i < cycles:
            print("☕ Short Break")
            countdown(short_break, "Break")
            
        else:
            print("🎉 Long Break")
            countdown(long_break, "Long Break")
            
#Main function 
def main():
    parser = argparse.ArgumentParser(description="Pomodoro Timer CLI Tool")
    parser.add_argument("--cycles", type=int, default=4, help="Number of work/breakcycles (default: 4)")
    parser.add_argument("--work", type=int, default=25, help="Work duration in minutes (default: 25)")
    parser.add_argument("--short-break", type=int, default=5, help="Short break in minutes (default: 5)")
    parser.add_argument("--long-break", type=int, default=15, help="Long break in minutes (default: 15)")
    args = parser.parse_args()
    
    start_pomodoro(cycles=args.cycles, work=args.work, short_break=args.short_break, long_break=args.long_break)
    

if __name__ == "__main__":
    main()
import sys
import time


def play_music(): 
    lyrics = [
        "How was I supposed to know",
        "This is how it gonna go?",
        "Thought that if I put you first enough" ,
        "We'll last for sure, last for sure (for sure)",
        "Remember our first kiss, was in a rental car",
        "Now I kinda wish it was a hit-and-run",
        "Crazy, I let you get this far",
        "But I was just young and dumb",
        
        "Six years gone down the drain",
        "I guess I'm half to blame"
       
    ] 
    delays = [0.5, 0.1, 0.6, 0.5, 0.6, 1.1, 0.5, 0.5, 0.7, 1.2]

    print(" TWENTIES-:\n")
    time.sleep(1.2)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.08)
        print()
        time.sleep(delays[i])
    
play_music()


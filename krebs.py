import time
import sys

def music_lyrics():
    
    lyrics_and_delays = [
        ("Talkin through your mom again", 0.5),
        ("Put this pride aside again", 0.5),
        ("I don't even know what time it is", 0.4),
        ("Is it even worth a try? Tell me, and I", 0.6),
        ("Couple things I can't defend", 0.5),
        ("I'm just tryna clean my hands of all that I've done", 0.7),
        ("Goin' green every time I send, don't it?", 0.5),
    ]

    print("--- Keeper A Colors Show ---")
    time.sleep(1.2)

   
    for line, delay in lyrics_and_delays:
        
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.04)  
        print()  
        time.sleep(delay)  

music_lyrics()

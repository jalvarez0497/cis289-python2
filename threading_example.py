"""
* Name         : file-name
* Author       : Jean Alvarez Robles
* Created      : Date
* Module       : 
* Topic        : 
* Description  : 
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""
import threading

print_lock = threading.Lock()

def thread_locker(my_word):
    with print_lock:
        print(my_word, end=" ")

my_sentence = ["I","want","this","to","end","up", "looking", "like", "a", "nice", "sentence"]

for x in my_sentence:
    thread = threading.Thread(target=thread_locker, args=(x, ))
    thread.start()
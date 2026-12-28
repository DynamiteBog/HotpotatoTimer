
import winsound
import time
import random

def bombasticTimer():
    print("Do you wish to start the funni timer? y/n")
    usein = input()
    if usein == 'y':
        while usein == 'y':
            timetotimer = random.randint(1, 300)
            print("The timer has been set to: ", timetotimer, " counting down.")
            for i in range (timetotimer):
                print(timetotimer - i, "Press 'ctrl + C' to cancel at any time")
                time.sleep(1)
            print("Time's up :)")
            beepnumber = 3
            for i in range (beepnumber):
                winsound.Beep(9000, 500)
                winsound.Beep(900, 250)
                winsound.Beep(90, 250)
            print("Do you wish to start the funni timer? y/n")
            usein = input()
    return

bombasticTimer()

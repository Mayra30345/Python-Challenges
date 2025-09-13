import random
import time
number=random.randint(1,100)
def intro():
    print("May I ask you for your name")
    name=input()
    print(name+",we are going to be playing a game. I am thinking of a number between 1 and 100")
    if (number%2==0):
        x='even'
    else:
        x='odd'
    print("\n This is an {} number".format(x))
    time.sleep(0.5)
    print("Go ahead Guess!")
def pick():
    guesses=0
    while guesses<6:
        time.sleep(.25)
        enter=input("Guess:  ")
        try:
            guess=int(enter)
            if guess<=100 and guess>1:
               guesses=guesses+1
               if guesses<6:
                if guess>number:
                 print("The guess is too high")
                if guess<number:
                  print("The guess is too low")
                if guess!=number:
                    print("Try again!")
                if guess>100 or guess<1:
                    print("The guess isnt in the number range.")
                    time.sleep(.25)
                    print("Please enter number within range.")
        except:
          print("I dont think"+enter+" is a number. sorry")
    if guess==number:
        guesses=str(guesses)
        print("Good Job! {name}! You guesses my number is {guesses} guesses!")
    if guess!=number:
        print("Nope. The number I was thinking of was" +str(number))
playagain="Yes"
while playagain=="yes" or playagain=="y" or playagain=="Yes":
    intro()
    pick()
    print("Do you want to play again")
    playagain=input()

    
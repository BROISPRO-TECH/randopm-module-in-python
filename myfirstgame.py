import random
playing=True
number=str(random.randint(1,20))
while playing:
    print("Give me your best \n")
    guess=input("Give me your best! \n")
    if number ==guess:
        print("You won the game!")
        print("The number was ",number)
        break
    else:
        print("Your guess isnt quite right pls try again \n")
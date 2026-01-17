# import random
# while True:
#     user_action=input("Enter a choice rock,paper or scissors:   ")
#     possible_actions=["rock","paper","scissors"]
#     computer_actions= random.choice(possible_actions)
#     print(f"\n You chose{user_action},computer chose{computer_actions}")

#     if user_action==computer_actions:
#         print(f"Both players have selected{user_action}Thats a draw or a tie")
#     elif user_action=="paper":
#         if computer_actions=="scissors":
#             print("sciiscors cut paper!You lose")
#         else:
#             print("Paper covers rock! You lose")
#     elif user_action=="paper":
#         if computer_actions =="rock":
#             print("Paper covers rock You win1!!")
#         else:
#             print("Scissors cuts paper! You win!")
#     else:
#         print("Rock smashes scissors! You lose")

#         play_again=input("play again (Yes/no)")
#         if play_again !="yes":
#             break
import random #

while True:  
    user_action = input("Enter a choice (rock, paper, scissors): ") #take input
    possible_actions = ["rock", "paper", "scissors"]
    
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")  
    

    if user_action == computer_action: 
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")

    play_again = input("Play again? (y/n): ")
    if play_again != "y":
        break 
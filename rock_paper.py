import random

while True:
    x =input("rock , paper , scissors ? (r/p/s) :").lower()
    words =[ "rock" ,"paper","scissors"]
    random_word= random.choice(words)

    if x == 'r':
        print("you chose : rock🪨")
        print(f"computer choose : {random_word}")
        if random_word == "paper":
            print("you lose")
        elif random_word == "scissors":
            print("you win")
        else :
            print("tie")    
            
    elif x == 'p':
        print("you chose : paper📃")
        print(f"computer choose : {random_word}")
        if random_word == "scissors":
            print("you lose")
        elif random_word == "rock":
            print("you win")
        else :
            print("tie") 

    elif x == 's':
        print("you chose : scissors✂️")
        print(f"computer choose : {random_word}")
        if random_word == "rock":
            print("you lose")
        elif random_word == "paper":
            print("you win")
        else :
            print("tie")         

    else :
        print("Invalid Choice !")

    choice = input("Continue ?(y/n) :").lower()
    if choice == 'n':
        print("Thank You for Playing !")
        break    

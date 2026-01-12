import random

def guess(x):
    random_number = random.randint(1,x)
    guess = 0

    while guess != random_number :
        guess = int(input(f"guess a number btw 1 and{x} : "))
        if guess < random_number :
            print("sorry ! guess agin too low")
        if guess > random_number :
            print("guess is two high.")
     
    print(f"congrats , you have the number {random_number} correct .") 

guess(20)
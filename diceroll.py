import random

while True:
    x= input("Roll the dice ? (y/n): ").lower()    
    if x == 'y':
       dice1=random.randint(1,6)
       dice2=random.randint(1,6)
       print(f"({dice1},{dice2})")
    elif x== 'n':
        print("thanks for playing")
        break
    else:
        print("invalid choice")
       
        

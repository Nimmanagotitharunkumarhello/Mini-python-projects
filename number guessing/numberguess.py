import random

target = random.randint(1, 100)

while True:
    user=int(input("Guess a number between 1 and 100: "))
    if(user==target):
        print("Congratulations! You guessed it right.")
        break
    elif(user<target):
        print("Too low! Try again.")
        
    else:
        print("Too high! Try again.")   
        
        
print("_____END OF GAME_____")        
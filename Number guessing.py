print("Very warm is very far\n","Warm is far\n","Very cold ")

max_lives = 5
secret = 29
print ("Welcome to the guessing game. Get lucky cause you don't have forever!")
print ("You have 5 lives.")
print ("I have hints if you do get it wrong")

while max_lives > 0:
    user = int(input("Please enter your number:"))
   
    if user == secret:
        print("Well done! You have cracked the secret number.")
        break
    

    difference = secret - user



    if difference <= 25:
        print("You are pretty cold! Try guessing a little less!")
        max_lives = max_lives - 1
        print (f"You have {max_lives} ❤️")
    elif difference >= 20:
        print ("Just cold! But you're getting there!")
        print (f"You have {max_lives} ❤️")
    elif difference <= 10:
        print ("You are warm.")
        max_lives = max_lives - 1
        print (f"You have {max_lives} ❤️")
    elif difference >= 5:
        print ("You are warmer")
        max_lives = max_lives - 1
        print (f"You have {max_lives} ❤️")
    elif user - secret <= 2:
        print("You are very warm")
        max_lives = max_lives - 1 
        print (f"You have {max_lives} ❤️")
    elif difference > 25:
        print ("You are freezing!!! Try something different!")
        max_lives = max_lives - 1
        print (f"You have {max_lives} ❤️")
    else: 
        print ("You are hot!")
        max_lives = max_lives - 1
        print (f"You have {max_lives} ❤️")
    
    if user != secret and max_lives == 0:
        print ("Sorry! You lost! WOMP WOMP!")
        print (f"The secret number was {secret}")
        break





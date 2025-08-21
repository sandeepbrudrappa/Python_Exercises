lucky = 16
guess = 15
if guess <= lucky - 3 :
    print("too low")
elif guess >= lucky + 3 :
    print("too high")
elif guess == 16 :
    print("correct")
elif guess >= lucky -2 and guess <= lucky + 2 :
    print("almost there")

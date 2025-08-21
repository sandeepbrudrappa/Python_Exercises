lucky = 16
guess = 15
if guess <= lucky - 3 :
    print("too low")
elif guess >= lucky + 3 :
    print("too high")
elif guess == 16 :
    print("correct")
else :
    print("almost there")

#treasure Islnad game
print("welcome to the treasure Island game. your mission is to find the treasure.")
step1 = input("do you want to go Left or Right? ").lower()
if step1 == "left":
    step2 = input("do you want to swim or wait? ").lower()
    if step2 == "wait":
        step3 = input("which door do you want to go to(blue/red/yellow)? ").lower()
        if step3 == "yellow":
            print("you win!")
        elif step3 == "red":
            print("game over!")
        elif step3 == "blue":
            print("game over!")
        else:
            print("game over!")   
    else:
        print("game over!")
else:
    print("game over!")
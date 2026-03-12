#Roller Coaster Allowance
height = int(input("what is you height: "))
bill = 0
if height >= 120:
    age = int(input("what is your age: "))
    
    if age < 12:
        bill = 5
        print("you must pay $5")
    elif age <= 18:
        bill = 7
        print("you must pay $7")
    elif height >= 120 and 45 <= age <= 50:
        print("it is free for you! pay $0")
    else:
        bill = 12
        print("you must pay $12")

    picture = str(input("do you need a picture(Y/N)? "))
    if picture == "Y":
        bill += 3
    print(f"your final bill is ${bill}")
else:
    print("your not allowd for the rollercoaster")

#pizza orderer
size = input("what size of pizza do you want(S/M/L)? ")
peperonni = input("do you want peperonni(Y/N)? ")
cheese = input("do you want extra cheese(Y/N)? ")
bill = 0
if size == "S":
    bill = 15
    if peperonni == "Y":
        bill += 2
    
elif size == "M":
    bill = 20
    if peperonni == "Y":
        bill += 3
elif size == "L":
    bill = 25
    if peperonni == "Y":
        bill += 3

if cheese == "Y":
    bill += 1
print(f"your finall bill is ${bill}")
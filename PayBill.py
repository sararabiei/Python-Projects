#who pays the food bill
import random
name = input("what are the people name? ")
seperate = name.split(", ")
len_seperate = len(seperate)
random_num = random.randint(0, len_seperate - 1)
result = seperate[random_num]
print(f"{result} must pay the bill")
#password generator(difficult version)
import random
letters= ['a','b','c', 'd', 'e', 'f', 'g', 'h','i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w','x','y','z']
numbers=['1','2','3','4','5','6','7','8','9']
symbols=['!', '#', '$','%','&','(', ')','*','+']
print("Welcome to the Password Generator!")
nr_letters=int(input("how many letters do you want in your password? "))
nr_numbers=int(input("how many numbers do you want in your password? "))
nr_symbols=int(input("how many symbols do you want in your password? "))

w = ""
w2 = []
one = random.sample(letters, k=nr_letters)
two = random.sample(numbers, k=nr_numbers)
three = random.sample(symbols, k=nr_symbols)
all = [letters, numbers, symbols]
four = [one, two, three]
for i in four:
    result = random.sample(four, k=3)
    w2 += i
final = random.sample(w2, k=len(w2))
for element in final:
    for part in element:
        w += str(part)
print(w)
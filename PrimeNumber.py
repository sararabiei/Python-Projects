#Prime Number challenge
while True:
    n = int(input("enter a number: "))

    def prime_checker(number):
        is_prime = True
        for i in range(2,number):
            if number % i == 0:
                is_prime = False
        if number == 1 or number == 0:
            print("not a Prime Number")
        elif is_prime:
            print("Prime Number")
        
        else:
            print("Not a prime number")

    prime_checker(number=n)
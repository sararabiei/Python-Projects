#Caesar Cipher
from cipher import logo
print(logo)

alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
             'v', 'w', 'x', 'y', 'z']

while True:
    def caesar():
        w = []
        x = ""
        direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
        text = str(input("Type your message:\n")).lower()
        shift = int(input("Type the shift number:\n"))

        for element in text:
            w += element
        for item in range(len(w)):
            if w[item] in alphabet:
                for element in range(len(alphabet)):
                    if w[item] == alphabet[element]:
                        if direction == "encode":
                            shift %= 26
                            x += alphabet[element - 26 + shift]
                        elif direction == "decode":
                            shift %= 26
                            x += alphabet[element - shift]
            else:
                x += w[item]
        print(f"your {direction}d code is: {x}")
    caesar()
    again = input("for running again type 'yes' else type 'no'\n")
    if again == "no":
        print("goodbye!")
        break
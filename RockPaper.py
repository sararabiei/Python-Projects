#more proffesional way (uncomment the Ascii above before running the below code)
scissors = '''
         ____________
        |      ______|    
________       _______
               _______|    
 ______________|             

'''
rock = '''
______________
             )
____         )
   |         )
   |_________)

'''
paper = '''
          ______________
_________|        ______)__      
                 __________)_  
                _____________)  
             ______________)
               ______)
'''

import random
package = [rock, paper, scissors]
pick = int(input("what do you choose? Type 0 for rock, 1 for paper and 2 for scissors.\n"))
if pick >= 3 or pick < 0:
    print("Invalid choice! you lose!")  
else:
    print(package[pick])
    x = random.randint(0, 2)
    print("computer choice:")
    print(package[x])
    if pick == x:
        print("this is a draw")
    elif pick == 2 and x == 0:
        print("you lose!")
    elif pick == 0 and x == 1:
        print("you lose!")
    elif pick == 1 and x == 2:
        print("you lose!")
    else:
        print("you win! hooray")
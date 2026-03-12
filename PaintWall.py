#Paint Wall
import math
height = int(input("height of wall: "))
width = int(input("width of wall: "))
coverage = 5
def color_wall(height, width, coverage):
    cans = math.ceil(height * width / coverage)
    print(f"you need {cans} to color the wall")
color_wall(height, width, coverage)
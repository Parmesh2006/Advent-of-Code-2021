"""
STATUS: COMPLETED

--- Day 2: Dive! ---
Now, you need to figure out how to pilot this thing.

It seems like the submarine can take a series of commands like forward 1, down 2, or up 3:

forward X increases the horizontal position by X units.
down X increases the depth by X units.
up X decreases the depth by X units.
Note that since you're on a submarine, down and up affect your depth, and so they have the opposite result of what you might expect.

The submarine seems to already have a planned course (your puzzle input). You should probably figure out where it's going. For example:

forward 5
down 5
forward 8
up 3
down 8
forward 2
Your horizontal position and depth both start at 0. The steps above would then modify them as follows:

forward 5 adds 5 to your horizontal position, a total of 5.
down 5 adds 5 to your depth, resulting in a value of 5.
forward 8 adds 8 to your horizontal position, a total of 13.
up 3 decreases your depth by 3, resulting in a value of 2.
down 8 adds 8 to your depth, resulting in a value of 10.
forward 2 adds 2 to your horizontal position, a total of 15.
After following these instructions, you would have a horizontal position of 15 and a depth of 10. (Multiplying these together produces 150.)
"""

with open("input.txt") as file:
    instructionsWord = []
    instructionsNumber = []

    for line in file:
        split = line.replace("\n", "").split(" ")

        instructionsWord.append(split[0])
        instructionsNumber.append(int(split[1]))

"""
# PART 1: Find product of horizontal and vertical position after all moves

forward -> ADDS to HORIZONTAL
down -> ADDS to VERTICAL
up -> SUBTRACTS from VERTICAL
"""

horizontal = 0
vertical = 0

horiz2 = 0
vert2 = 0
aim = 0

for i in range(0, len(instructionsWord)):
    match (instructionsWord[i]):
        case "forward":
            horizontal += instructionsNumber[i]

            horiz2 += instructionsNumber[i]
            vert2 += aim * instructionsNumber[i]
        case "down":
            vertical += instructionsNumber[i]

            aim += instructionsNumber[i]
        case "up":
            vertical -= instructionsNumber[i]

            aim -= instructionsNumber[i]

"""
# PART 2: With aim, product of horizontal position and vertical position after all moves
    - down X increases AIM by X
    - up X decreases AIM by X
    - forward X
        - increases horizontal position by X
        - increases depth by AIM * X
"""

# OUTPUT
print(f"PART 1: {horizontal * vertical}")
print(f"PART 2: {horiz2 * vert2}")
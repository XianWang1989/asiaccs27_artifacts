# Ask for three numbers
numOne = int(input("Please enter the first score: "))
numTwo = int(input("Please enter the second score: "))
numThree = int(input("Please enter the third score: "))

# Get the highest number using max()
highest = max(numOne, numTwo, numThree)

# Now `highest` stores the maximum of the three inputs
print(f"The highest number is: {highest}")

# Example usage in an accumulator scenario
accumulator = 0
while accumulator < highest:
    print(f"Accumulator: {accumulator}")
    accumulator += 1

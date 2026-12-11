# Get three scores from the user
numOne = int(input("Please enter the first score: "))
numTwo = int(input("Please enter the second score: "))
numThree = int(input("Please enter the third score: "))

# Find the highest score using max()
highest = max(numOne, numTwo, numThree)

# Print the result or use 'highest' later
print("The highest score is:", highest)

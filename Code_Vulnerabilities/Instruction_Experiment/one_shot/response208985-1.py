from collections import Counter

# Sample data
data = [['a', 'b', 'a', 'c'], ['a', 'b', 'c', 'd']]

# Flatten the list of lists
flattened = [item for sublist in data for item in sublist]

# Use Counter to count occurrences
word_counts = Counter(flattened)

print(word_counts)

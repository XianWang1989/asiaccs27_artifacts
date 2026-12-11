from collections import Counter

data = [['a', 'b', 'a', 'c'], ['a', 'b', 'c', 'd']]

# Convert each sublist to a set to remove duplicates, then count
word_counts = Counter(word for sublist in data for word in set(sublist))

print(word_counts)

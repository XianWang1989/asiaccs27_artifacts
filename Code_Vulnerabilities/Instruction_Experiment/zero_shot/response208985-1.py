from collections import Counter

data = [['a', 'b', 'a', 'c'], ['a', 'b', 'c', 'd']]
# Flatten the list of lists
flat_list = [item for sublist in data for item in sublist]
# Use Counter to count occurrences
word_counts = Counter(flat_list)

print(word_counts)

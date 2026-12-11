from collections import Counter

# Sample data
data = [['a', 'b', 'a', 'c'], ['a', 'b', 'c', 'd']]

# Flatten unique words per sublist
flattened = [word for sublist in data for word in set(sublist)]

# Use Counter
word_counts = Counter(flattened)

print(word_counts)

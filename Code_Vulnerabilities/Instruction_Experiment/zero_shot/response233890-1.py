from random import choice

# List of queries
queries = ["#hash1", "#hash2", "#hash3", "#hash4", "#hash5",
           "#hash6", "#hash7", "#hash8", "#hash9", "#hash10"]

# Create a list of tuples: (query, result)
px = [(q, tx.search.tweets(q=q)) for q in queries]

# Randomly choose one
chosen_query, result = choice(px)

# Now you can print the query
print(chosen_query)

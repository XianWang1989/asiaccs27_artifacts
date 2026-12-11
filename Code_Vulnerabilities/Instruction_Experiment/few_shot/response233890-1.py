import random
import logging.config
import requests

# Define search queries
queries = ["#hash1", "#hash2", "#hash3", "#hash4", "#hash5",
           "#hash6", "#hash7", "#hash8", "#hash9", "#hash10"]

# Store both the query and the result
searches = [{"query": q, "result": tx.search.tweets(q=q)} for q in queries]

# Pick one at random
selected = random.choice(searches)

# Access and print the original query
print("Selected query:", selected["query"])

# Access the actual result
tweets = selected["result"]

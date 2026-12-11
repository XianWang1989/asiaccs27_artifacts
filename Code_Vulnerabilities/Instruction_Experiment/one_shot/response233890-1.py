from random import choice

# Simulating tx.search.tweets function
def fake_tweet_search(q):
    return {"results": [], "query": q}  # Mocked response including the query

# List of (query_string, result) pairs
searches = [
    ("#hash1", fake_tweet_search(q="#hash1")),
    ("#hash2", fake_tweet_search(q="#hash2")),
    ("#hash3", fake_tweet_search(q="#hash3")),
    ("#hash4", fake_tweet_search(q="#hash4")),
    ("#hash5", fake_tweet_search(q="#hash5")),
    ("#hash6", fake_tweet_search(q="#hash6")),
    ("#hash7", fake_tweet_search(q="#hash7")),
    ("#hash8", fake_tweet_search(q="#hash8")),
    ("#hash9", fake_tweet_search(q="#hash9")),
    ("#hash10", fake_tweet_search(q="#hash10")),
]

# Choose one at random
query, result = choice(searches)

# Print the original query
print(query)

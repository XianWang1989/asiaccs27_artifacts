# Dummy functions for testing
class DummyAPI:
    def PostDirectMessage(self, user, message):
        return f"Message to {user}: {message}"

def postmarket(user, tval):
    return f"Posting market info for {user} with value {tval}"

# Setup
api = DummyAPI()
user = "Alice"
tval = "BrandX"

print(postback(1, user, tval))
print(postback(2, user, tval))
print(postback(3, user, tval))
print(postback(4, user, tval))  # Returns None

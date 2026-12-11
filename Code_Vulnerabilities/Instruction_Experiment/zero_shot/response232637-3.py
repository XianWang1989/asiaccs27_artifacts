from package import modules

question = input("Please enter your question: ").lower()

for mod in modules:
    if mod.handle(question):
        break
else:
    print("Sorry, I don't understand your question.")

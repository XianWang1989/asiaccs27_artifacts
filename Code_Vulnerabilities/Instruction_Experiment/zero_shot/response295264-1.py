class User:
    def __init__(self, title):
        self.title = title
        self.cards = {}  # Fixed typo: changed 'rank' to 'cards'

    def addCard(self, compID, number):
        if compID in self.cards and number > self.cards[compID]:
            self.cards[compID] = number
        elif compID not in self.cards:
            self.cards[compID] = number   

    def __str__(self):
        card_list = []
        for compID, number in self.cards.items():
            final = f"{compID}-{number}"
            card_list.append(final)
        card_list.sort()
        # Join the list with commas and format the string to look like desired output
        return f"{self.title}: Card scores: [ {', '.join(card_list)} ]"

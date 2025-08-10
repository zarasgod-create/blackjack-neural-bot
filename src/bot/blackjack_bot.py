class BlackjackBot:
    def __init__(self):
        self.hand = []
        self.dealer_hand = []
        self.deck = self.shuffle_deck()

    def shuffle_deck(self):
        import random
        deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4
        random.shuffle(deck)
        return deck

    def deal_card(self):
        return self.deck.pop()

    def evaluate_hand(self, hand):
        value = sum(hand)
        aces = hand.count(11)
        while value > 21 and aces:
            value -= 10
            aces -= 1
        return value

    def make_move(self):
        while True:
            hand_value = self.evaluate_hand(self.hand)
            if hand_value < 17:
                self.hand.append(self.deal_card())
            else:
                break

    def play_game(self):
        self.hand.append(self.deal_card())
        self.hand.append(self.deal_card())
        self.dealer_hand.append(self.deal_card())
        self.dealer_hand.append(self.deal_card())

        self.make_move()
        dealer_value = self.evaluate_hand(self.dealer_hand)

        return self.evaluate_hand(self.hand), dealer_value
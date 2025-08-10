def calculate_hand_value(hand):
    value = 0
    aces = 0
    for card in hand:
        if card in ['J', 'Q', 'K']:
            value += 10
        elif card == 'A':
            aces += 1
            value += 11
        else:
            value += int(card)
    
    while value > 21 and aces:
        value -= 10
        aces -= 1
    
    return value

def shuffle_deck(deck):
    import random
    random.shuffle(deck)
    return deck

def deal_card(deck):
    return deck.pop() if deck else None
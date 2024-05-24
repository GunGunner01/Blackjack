deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 'A']
numOfDifferentCards = len(deck)

# Function to calculate the value of a hand, including special handling for Aces
def calculate_hand_value(cards):
    values = []
    ace_count = 0
    for card in cards:
        if card == 'A':
            values.append(11)  # Initially consider Ace as 11
            ace_count += 1
        else:
            values.append(card)
    
    total_value = sum(values)
    # If total value exceeds 21 and there's an Ace counted as 11, reduce its value to 1
    while total_value > 21 and ace_count > 0:
        total_value -= 10
        ace_count -= 1
    
    return total_value

for draw_1 in range(0, numOfDifferentCards):
    for draw_2 in range(0, numOfDifferentCards):
        hand = [deck[draw_1], deck[draw_2]]
        hand_value = calculate_hand_value(hand)

        # Draw a third card if the total value is less than 17
        if hand_value < 17:
            for draw_3 in range(0, numOfDifferentCards):
                new_hand = hand + [deck[draw_3]]
                new_hand_value = calculate_hand_value(new_hand)
                print(*new_hand, '=', new_hand_value)
        else:
            print(*hand, '=', hand_value)

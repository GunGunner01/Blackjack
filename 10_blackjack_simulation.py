import random

# Import strategies
from Strategy import HARD_STRATEGY, SOFT_STRATEGY, PAIRS_STRATEGY

cards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', '10', '10', '10', 'A']


# Function to simulate drawing a card
def draw_card(hand):
    new_card = random.choice(cards)
    hand.append(new_card)


# Function to calculate the total value of a hand
def calculate_hand_value(hand):
    if len(hand) == 2 and 'A' in hand and '10' in hand:
        return 'Blackjack'

    value = 0
    ace_count = 0

    for card in hand:
        if card == 'A':
            value += 11
            ace_count += 1
        else:
            value += int(card)

    while value > 21 and ace_count:
        value -= 10
        ace_count -= 1

    return value if value <= 21 else 'Bust'


# Function to evaluate wether a hand consists of a pair
def is_pair(hand):
    if len(hand) != 2:
        return False
    return hand[0] == hand[1]


# Function to evaluate wether a hand is a soft hand
def is_soft(hand):
    if 'A' in hand:
        # Temporarily treat Ace as 1 instead of 11 and check the value
        temp_value = sum(11 if card == 'A' else int(card) for card in hand)
        # A hand is "soft" if the temporary value (with Ace as 11) is <= 21 and there's an Ace
        return temp_value <= 21
    return False


# Function to evaluate what action to take with pairs
def get_pair_strategy(dealer_upcard, hand):
    if not is_pair(hand):
        raise Exception(
            "get_pair_strategy() method should only be called with Pairs!")

    return PAIRS_STRATEGY[dealer_upcard][hand[0]]


# Function to evaluate what action to take with soft hands
def get_soft_strategy(dealer_upcard, hand):
    if not is_soft(hand):
        raise Exception(
            "get_soft_strategy() method should only be called with soft hands!")

    return SOFT_STRATEGY[dealer_upcard][calculate_hand_value(hand)]


# Function to evaluate what action to take with hard hands
def get_hard_strategy(dealer_upcard, hand):
    if is_soft(hand) or is_pair(hand):
        raise Exception(
            "get_hard_strategy() method should only be called with hard hands!")

    return HARD_STRATEGY[dealer_upcard][calculate_hand_value(hand)]


# --------------------------------------------------------------------------------------------------

# Function to simulate a dealer hand
def simulate_dealer_hand(dealer_upcard):
    dealer_hand = [dealer_upcard]

    while True:
        hand_value = calculate_hand_value(dealer_hand)

        if hand_value == 'Blackjack':
            return 'Blackjack'
        elif hand_value == 'Bust':
            return 'Bust'
        elif isinstance(hand_value, int) and hand_value >= 17:
            return str(hand_value)

        draw_card(dealer_hand)


# Function to simulate a game of blackjack
def play_one_game_of_blackjack(PREDEFINED_DEALER_RESULT, player_single_card):
    # Initialize hands
    player_hand = [player_single_card] if player_single_card else []
    dealer_hand = []

    # Draw initial two cards for player and dealer
    draw_card(player_hand)
    draw_card(dealer_hand)
    dealer_upcard = dealer_hand[0]
    if not player_single_card:
        draw_card(player_hand)

    # Player's turn
    is_action_split = False
    while True:
        if is_pair(player_hand):
            action = get_pair_strategy(dealer_upcard, player_hand)
        elif is_soft(player_hand):
            action = get_soft_strategy(dealer_upcard, player_hand)
        else:
            action = get_hard_strategy(dealer_upcard, player_hand)

        if action == 'S':  # Stand
            break
        elif action == 'H':  # Hit
            draw_card(player_hand)
        elif action == 'D':  # Double
            draw_card(player_hand)
            break
        elif action == 'S':  # Split
            is_action_split = True
            break

        player_result = calculate_hand_value(player_hand)
        if player_result == 'Bust':
            return -1

    # Dealer's turn
    if not PREDEFINED_DEALER_RESULT:
        dealer_result = simulate_dealer_hand(dealer_upcard)
    else:
        dealer_result = PREDEFINED_DEALER_RESULT

    if is_action_split:
        return play_one_game_of_blackjack(dealer_result, player_hand[0]) + play_one_game_of_blackjack(dealer_result, player_hand[0])

    if dealer_result == 'Blackjack':
        if player_result == 'Blackjack':
            return 0
        return -1
    elif dealer_result == 'Bust':
        return 1

    if int(player_result) > int(dealer_result):
        return 1
    elif int(player_hand) < int(dealer_hand):
        return 1
    else:
        return 0


if __name__ == "__main__":
    result = play_one_game_of_blackjack(None, None)
    # print(result)
    pass

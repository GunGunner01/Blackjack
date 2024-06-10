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

    return value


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
def get_pair_strategy(hand, dealer_upcard):
    if not is_pair(hand):
        raise Exception(
            "get_pair_strategy() method should only be called with Pairs!")

    return PAIRS_STRATEGY[dealer_upcard][hand[0]]


# Function to evaluate what action to take with soft hands
def get_soft_strategy(hand, dealer_upcard):
    if not is_soft(hand):
        raise Exception(
            "get_soft_strategy() method should only be called with soft hands!")

    return SOFT_STRATEGY[dealer_upcard][str(calculate_hand_value(hand))]


# Function to evaluate what action to take with hard hands
def get_hard_strategy(hand, dealer_upcard):
    if is_soft(hand) or is_pair(hand):
        raise Exception(
            "get_hard_strategy() method should only be called with hard hands!")

    return HARD_STRATEGY[dealer_upcard][str(calculate_hand_value(hand))]


# --------------------------------------------------------------------------------------------------

# Function to simulate a dealer hand
def simulate_dealer_hand(dealer_upcard):
    dealer_hand = [dealer_upcard]

    while calculate_hand_value(dealer_hand) < 17:
        draw_card(dealer_hand)

    hand_value = calculate_hand_value(dealer_hand)

    if hand_value == 21 and len(dealer_hand) == 2:
        return 'Blackjack'
    elif hand_value > 21:
        return 'Bust'
    else:
        return str(hand_value)


# Function to simulate a game of blackjack
def play_one_game_of_blackjack():
    # Initialize hands
    player_hand = []
    dealer_hand = []

    # Draw initial two cards for player and dealer
    draw_card(player_hand)
    draw_card(player_hand)
    draw_card(dealer_hand)

    dealer_upcard = dealer_hand[0]

    # Player's turn
    while True:
        if is_pair(player_hand):
            action = get_pair_strategy(player_hand, dealer_upcard)
        elif is_soft(player_hand):
            action = get_soft_strategy(player_hand, dealer_upcard)
        else:
            action = get_hard_strategy(player_hand, dealer_upcard)

        if action == 'S':  # Stand
            break
        elif action == 'H':  # Hit
            draw_card(player_hand)
        elif action == 'D':  # Double
            draw_card(player_hand)
            break
        elif action == 'Split':
            # TODO
            # For simplicity, assume we don't handle split hands in this simulation
            draw_card(player_hand)

        if calculate_hand_value(player_hand) > 21:
            return 'Player Bust'

    # Dealer's turn
    dealer_result = simulate_dealer_hand(dealer_upcard)

    if dealer_result == 'Blackjack':
        return 'Dealer Blackjack'
    elif dealer_result == 'Bust':
        return 'Dealer Bust'

    dealer_hand_value = int(dealer_result)
    player_hand_value = calculate_hand_value(player_hand)

    if player_hand_value > dealer_hand_value:
        return 'Player Wins'
    elif player_hand_value < dealer_hand_value:
        return 'Dealer Wins'
    else:
        return 'Push'


def play_blackjack_after_split(player_start_card, dealer_upcard):
    player_hand_1 = [player_start_card]
    player_hand_2 = [player_start_card]


if __name__ == "__main__":
    # result = play_one_game_of_blackjack()
    # print(result)
    pass

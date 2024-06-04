# Initialize the data for the dealer's hand probabilities
from enum import Enum, auto
dealer_hand_probabilities = {
    '2': {'Bust': 0.3535, '17': 0.1398, '18': 0.1349, '19': 0.1296, '20': 0.1240, '21': 0.1181, 'Blackjack': 0.0000},
    '3': {'Bust': 0.3739, '17': 0.1351, '18': 0.1305, '19': 0.1254, '20': 0.1203, '21': 0.1147, 'Blackjack': 0.0000},
    '4': {'Bust': 0.3944, '17': 0.1307, '18': 0.1259, '19': 0.1215, '20': 0.1164, '21': 0.1111, 'Blackjack': 0.0000},
    '5': {'Bust': 0.4164, '17': 0.1223, '18': 0.1222, '19': 0.1178, '20': 0.1130, '21': 0.1083, 'Blackjack': 0.0000},
    '6': {'Bust': 0.4234, '17': 0.1655, '18': 0.1064, '19': 0.1063, '20': 0.1015, '21': 0.0970, 'Blackjack': 0.0000},
    '7': {'Bust': 0.2624, '17': 0.3684, '18': 0.1379, '19': 0.0786, '20': 0.0787, '21': 0.0740, 'Blackjack': 0.0000},
    '8': {'Bust': 0.2447, '17': 0.1286, '18': 0.3593, '19': 0.1286, '20': 0.0692, '21': 0.0695, 'Blackjack': 0.0000},
    '9': {'Bust': 0.2283, '17': 0.1199, '18': 0.1200, '19': 0.3511, '20': 0.1200, '21': 0.0609, 'Blackjack': 0.0000},
    '10': {'Bust': 0.2120, '17': 0.1115, '18': 0.1117, '19': 0.1114, '20': 0.3421, '21': 0.0345, 'Blackjack': 0.0768},
    'A': {'Bust': 0.1733, '17': 0.1192, '18': 0.1190, '19': 0.1193, '20': 0.1192, '21': 0.0422, 'Blackjack': 0.3078}
}


class PlayerAction(Enum):
    STAND = auto()
    HIT = auto()
    DOUBLE = auto()


def calculate_expected_gain(player_total, dealer_card, dealer_hand_probabilities):
    """
    Calculate the expected gain for a player's hand based on the dealer's upcard and predefined probabilities of the dealer's possible outcomes.

    Parameters:
        player_total (int): The total value of the player's hand.
        dealer_card (str): The dealer's upcard, which is a key in the dealer_hand_probabilities dictionary.
        dealer_hand_probabilities (dict): A dictionary containing the probabilities of various outcomes (Bust, 17, 18, 19, 20, 21, Blackjack) for each possible dealer upcard.

    Returns:
        float: The expected gain for the player, calculated as the weighted average of the outcomes based on the dealer's probabilities. The gain is adjusted for the specific payout rules:
            - Dealer wins: payout is 0.
            - Player wins: payout is 2.
            - Standoff: payout is 1.
    """
    outcomes = dealer_hand_probabilities[dealer_card]
    expected_gain = 0

    # Calculate gain for each dealer outcome
    for outcome, probability in outcomes.items():
        if outcome == "Bust":
            # Dealer busts, player wins
            result = 2
        elif outcome == "Blackjack":
            # If the dealer hits Blackjack, check player's hand
            if player_total == 21:  # Assuming no Blackjack distinction for player
                result = 1  # Standoff
            else:
                result = 0  # Dealer wins
        else:
            # Compare dealer outcome to player total
            dealer_total = int(outcome) if outcome.isdigit() else 0
            if dealer_total > player_total:
                result = 0  # Dealer wins
            elif dealer_total < player_total:
                result = 2  # Player wins
            else:
                result = 1  # Push, standoff

        # Add weighted result to the expected gain
        expected_gain += result * probability

    return expected_gain


def calculate_expected_gain_on_hit(dealer_card, player_total, is_soft, dealer_hand_probabilities):
    """
    Calculate the expected gain for a player deciding to hit another card based on the dealer's upcard and whether the hand is soft. This function simulates the player drawing one more card and calculates the expected gain for each possible new hand total.

    Parameters:
        dealer_card (str): The dealer's upcard, which influences the dealer's outcome probabilities.
        player_total (int): The total value of the player's cards.
        is_soft (bool): True if the player's hand is soft (contains an Ace counted as 11), otherwise False.
        dealer_hand_probabilities (dict): A dictionary mapping dealer upcards to outcome probabilities.

    Returns:
        float: The expected gain for the player after hitting one more card, with payouts being 2 for a win, 1 for a standoff, and 0 for a loss.
    """
    new_hand_probabilities = {}
    expected_gain = 0

    # Calculate probabilities for new hand totals after hitting
    for card in range(1, 11):  # Assuming 1 is Ace, which can be 1 or 11
        if card == 1 and is_soft:  # Handle Ace differently if the hand is already soft
            new_total = player_total + 1  # Ace as 1 since adding 11 would bust
        else:
            new_total = player_total + \
                (11 if card == 1 and player_total <= 10 else card)

        if new_total > 21:
            continue  # This will lead to a bust, so ignore these cases for now

        if new_total not in new_hand_probabilities:
            new_hand_probabilities[new_total] = 0
        new_hand_probabilities[new_total] += 1 / \
            13  # Probability of drawing any card

    # Calculate expected gain for each possible new hand total
    for total, probability in new_hand_probabilities.items():
        gain = calculate_expected_gain(
            total, dealer_card, dealer_hand_probabilities)
        expected_gain += gain * probability

    return expected_gain


def determine_hit_or_stand(player_total, is_soft, dealer_card, dealer_hand_probabilities):
    """
    Determine the best player action (Stand or Hit) based on the expected gains for each action.

    Parameters:
        player_total (int): The total value of the player's cards.
        is_soft (bool): True if the player's hand is soft (contains an Ace counted as 11), otherwise False.
        dealer_card (str): The dealer's upcard, which influences the dealer's outcome probabilities.

    Returns:
        PlayerAction: The recommended player action based on the calculated expected gains.
    """
    # TODO is_soft problem
    # If hitting does not lead to a Bust, always hit
    if player_total <= 11:
        return PlayerAction.HIT

    # Calculate the expected gain from standing
    expected_gain_stand = calculate_expected_gain(
        player_total, dealer_card, dealer_hand_probabilities)

    # Calculate the expected gain from hitting
    expected_gain_hit = calculate_expected_gain_on_hit(
        dealer_card, player_total, is_soft, dealer_hand_probabilities)

    # Determine the best action
    if expected_gain_hit > expected_gain_stand:
        return PlayerAction.HIT
    else:
        return PlayerAction.STAND

# Example usage: Player has a total of 11, soft hand (could be an Ace used as 1 or 11), dealer shows '6'
# dealer_upcard = '2'
# player_total = 12
# is_soft = False
# action = best_player_action(player_total, is_soft,
#                             dealer_upcard, dealer_hand_probabilities)
# print(f"The best action for the player is to: {action.name}")

# # Example usage: Player has a total of 12, no Ace (soft hand would be irrelevant here), dealer shows '2'
# dealer_upcard = '2'
# player_total = 12
# is_soft = False
# print("Expected gain if player hits:", calculate_expected_gain_on_hit(
#     dealer_upcard, player_total, is_soft, dealer_hand_probabilities))

# Example usage:
# player_hand = 12
# dealer_upcard = '2'
# print("Expected gain for player's hand of {} against dealer's {}:".format(player_hand, dealer_upcard),
#       calculate_expected_gain(player_hand, dealer_upcard, dealer_hand_probabilities))


# Example of how to access the probability of busting when the first card is an Ace
# print("Probability of busting with an Ace:",
#       dealer_hand_probabilities['A']['Bust'])


# ----------------------------------------------------------------------------------------------
# ----------------------------------------------------------------------------------------------


# Initialize the table
player_totals = list(range(5, 22))  # Player totals from 5 to 21
dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
action_table = [['' for _ in dealer_upcards] for _ in player_totals]

# Populate the table
for i, player_total in enumerate(player_totals):
    for j, dealer_card in enumerate(dealer_upcards):
        # Consider soft only if it's exactly 11 (for simplification)
        is_soft = (player_total == 11)
        action = determine_hit_or_stand(
            player_total, is_soft, dealer_card, dealer_hand_probabilities)
        action_table[i][j] = action.name

# Print the filled table
print("    " + "\t".join(dealer_upcards))
for total, row in zip(player_totals, action_table):
    print(f"{total}\t" + "\t".join(row))

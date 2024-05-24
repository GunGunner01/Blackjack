# Initialize the data for the dealer's hand probabilities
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

# Example of how to access the probability of busting when the first card is an Ace
# print("Probability of busting with an Ace:",
#       dealer_hand_probabilities['A']['Bust'])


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


# Example usage:
player_hand = 12
dealer_upcard = '2'
print("Expected gain for player's hand of {} against dealer's {}:".format(player_hand, dealer_upcard),
      calculate_expected_gain(player_hand, dealer_upcard, dealer_hand_probabilities))

from Values import dealer_probs

# Aces will be counted always as 1, since we start with a hand value of 11.
prob_cards = {
    2: 1/13, 3: 1/13, 4: 1/13, 5: 1/13, 6: 1/13, 7: 1/13, 8: 1/13, 9: 1/13, 10: 4/13, 1: 1/13
}


def calculate_ev(player_total, dealer_upcard):
    """
    Calculates the expected value (EV) for the player if they choose to hit (only once).

    Args:
        player_total (int): The total value of the player's hand.
        dealer_upcard (str): The dealer's upcard.

    Returns:
        float: The expected value of hitting based on the probabilities of drawing each card and the dealer's outcomes.
    """
    expected_value_hit = 0
    for card, card_prob in prob_cards.items():
        new_player_total = player_total + card

        if new_player_total > 21:
            expected_value_hit += card_prob * -1  # Loose if Bust
        else:
            dealer_probs_upcard = dealer_probs[dealer_upcard]
            for dealer_end_value, dealer_prob in dealer_probs_upcard.items():
                if dealer_end_value == 'Bust' or (dealer_end_value.isdigit() and int(dealer_end_value) < new_player_total):
                    expected_value_hit += card_prob * dealer_prob  # Win

                # If dealer has Blackjack we always lose (since non of the payer_total inputs is Blackjack)
                elif dealer_end_value == 'BlackJ' or (dealer_end_value.isdigit() and int(dealer_end_value) > new_player_total):
                    expected_value_hit -= card_prob * dealer_prob  # Loose

    return expected_value_hit


def main():
    """
    Initializes a gain table for specific player hands against all possible dealer upcards.
    Fills the gain table with the expected values of hitting (once) and prints it.

    The table header consists of dealer upcards, and each row represents a player hand.
    The calculated expected value of hitting is displayed in a tabular format.
    """
    player_hands = ['20', '19', '18', '17', '16', '15', '14', '13', '12', '11', '10', '9']
    dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
    gain_table = [['' for _ in dealer_upcards] for _ in player_hands]

    for i, hand in enumerate(player_hands):
        for j, upcard in enumerate(dealer_upcards):
            if int(hand) > 21:
                gain_table[i][j] = -1.0
            else:
                gain_table[i][j] = calculate_ev(int(hand), upcard)

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(map(lambda x: f"{x:.4f}", row)))


if __name__ == "__main__":
    main()

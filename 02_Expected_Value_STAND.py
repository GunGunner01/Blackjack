from values import dealer_probs


def calculate_profit(player_hand, dealer_card):
    """
    Calculates the expected profit for a player's hand based on the dealer's upcard.

    Args:
        player_hand (str): The player's hand, either as a point value (e.g., '17') or as 'BlackJ' for a blackjack.
        dealer_card (str): The dealer's upcard.

    Returns:
        float: The expected profit based on the probabilities of the possible dealer outcomes.
    """
    outcomes = dealer_probs[dealer_card]
    result = 0.0

    player_value = 100 if player_hand == 'BlackJ' else int(
        player_hand)

    # Loop through dealer outcomes and calculate profit
    for outcome, probability in outcomes.items():
        dealer_total = 0 if outcome == 'Bust' else 100 if outcome == 'BlackJ' else int(
            outcome)

        if player_value == 100 and dealer_total < 100:
            result += 1.5 * probability  # Player wins with Blackjack
        elif dealer_total < player_value:
            result += probability  # Player wins
        elif dealer_total > player_value:
            result -= probability  # Player loses

    return result


def main():
    """
    Initializes a gain table for specific player hands against all possible dealer upcards.
    Fills the gain table with the expected profits and prints it.

    The table header consists of dealer upcards, and each row represents a player hand.
    The calculated expected profit is displayed in a tabular format.
    """

    # Initialize the table with specific player hands
    player_hands = ['16', '17', '18', '19', '20', '21', 'BlackJ']
    dealer_upcards = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'A']
    gain_table = [['' for _ in dealer_upcards] for _ in player_hands]

    # Populate the table
    for i, player_hand in enumerate(player_hands):
        for j, dealer_card in enumerate(dealer_upcards):
            profit = calculate_profit(player_hand, dealer_card)
            gain_table[i][j] = f"{profit:.4f}"

    # Print the filled table with adjusted header
    print("        " + "\t".join(dealer_upcards))
    for hand, row in zip(player_hands, gain_table):
        print(f"{hand}\t" + "\t".join(row))


if __name__ == "__main__":
    main()
